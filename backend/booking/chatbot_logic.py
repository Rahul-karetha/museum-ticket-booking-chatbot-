import sys, os
from bson import ObjectId
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../")))
import streamlit as st
from langgraph.graph import MessagesState, StateGraph, END, START
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import AzureChatOpenAI
from langchain_core.tools import tool
from langgraph.prebuilt import tools_condition, ToolNode
import sqlite3
from datetime import datetime
import qrcode
from io import BytesIO
from PIL import Image
import base64
from backend.booking.mongo_connection import museums_collection, events_collection, bookings_collection
from uuid import uuid4

# ---------- Tools ----------

@tool
def list_museum_events(museum_name: str = "", user_email: str = None) -> str:
    """list museum tickets for a selected event and quantity, reduces available seats in MongoDB."""
    if user_email:
        tickets = list(bookings_collection.find({"user_email": user_email}, {"_id": 0}))
        if not tickets:
            return "📋 You have no booked tickets at the moment."

        response = "🎫 Your booked tickets:\n\n"
        for idx, ticket in enumerate(tickets, start=1):
            response += (
                f"{idx}. Event: {ticket['event_name']}\n"  # ✅ use event_name
                f"   🏛️ Museum: {ticket.get('museum', 'N/A')}\n"
                f"   📍 Location: {ticket.get('location', 'N/A')}\n"
                f"   📅 Date: {ticket.get('date', 'N/A')}\n"
                f"   🎟️ Tickets: {ticket['count']}\n"  # ✅ use count
                f"   💵 Total Paid: ₹{ticket['total']}\n"  # ✅ use total
                f"   🆔 Booking ID: {ticket['booking_id']}\n"
                f"   ![QR Code](data:image/png;base64,{ticket['qr_code']})\n\n"
            )
        return response.strip()

    query = {}
    if museum_name:
        museum = museums_collection.find_one(
            {"name": {"$regex": museum_name, "$options": "i"}}
        )
        if museum:
            query["museum_id"] = museum["id"]

    events = list(events_collection.find(query))
    if not events:
        return "❌ No events found for this museum at the moment."

    response = "🎭 Available events:\n\n"
    for idx, e in enumerate(events, start=1):
        museum = museums_collection.find_one({"_id": ObjectId(e["museum_id"])})
        museum_name = museum["name"] if museum else "Unknown Museum"
        location = museum["location"] if museum else "Unknown Location"

        response += (
            f"{idx}. {e['name']}\n"
            f"   🏛️ Museum: {museum_name}\n"
            f"   📍 Location: {location}\n"
            f"   📅 Date: {e.get('date', 'N/A')} {e.get('time', '')}\n"
            f"   💵 Price: ₹{e.get('price', 'N/A')}\n"
            f"   🆔 Event ID: {e['_id']}\n\n"
        )

    return response.strip()

@tool
def book_ticket(event_id: str, count: int, user_email: str = "guest@example.com") -> str:
    """Books museum tickets for a selected event and quantity, reduces available seats in MongoDB."""
    try:
        event = events_collection.find_one({"_id": ObjectId(event_id)})
    except Exception:
        return "❌ Invalid Event ID format."

    if not event:
        return "❌ Event not found."

    if event.get("available_seats", 0) < count:
        return f"❌ Only {event.get('available_seats', 0)} seats available for {event['name']}."

    total = count * event.get("price", 0)
    booking_id = str(uuid4())[:8]

    # Generate QR with booking info
    qr_data = f"BookingID: {booking_id}\nEvent: {event['name']}\nUser: {user_email}\nTickets: {count}\nTotal: ₹{total}"
    qr = qrcode.QRCode(version=1, box_size=8, border=4)
    qr.add_data(qr_data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")

    buffer = BytesIO()
    img.save(buffer, format="PNG")
    encoded_qr = base64.b64encode(buffer.getvalue()).decode()

    # Save booking
    booking_doc = {
        "booking_id": booking_id,
        "event_id": str(event["_id"]),
        "event_name": event["name"],
        "museum_id": event["museum_id"],
        "user_email": user_email,
        "count": count,
        "total": total,
        "qr_code": encoded_qr,
        "status": "confirmed",
        "created_at": datetime.now()
    }
    bookings_collection.insert_one(booking_doc)

    # Update available seats
    events_collection.update_one(
        {"_id": event["_id"]},
        {"$inc": {"available_seats": -count}}
    )

    return (
        f"✅ Booking Confirmed!\n\n"
        f"Booking ID: {booking_id}\n"
        f"Event: {event['name']}\n"
        f"Tickets: {count}\n"
        f"Total Paid: ₹{total}\n\n"
        f"🎟️ Here is your QR Code:\n\n"
        f"![QR Code](data:image/png;base64,{encoded_qr})"
    )

# ---------- LLM Setup ----------
llm = AzureChatOpenAI(
    model="gpt-4o",
    temperature=0.5,
    api_key="enter your API key",  # Your Azure OpenAI Key
    azure_deployment="gpt-4o",
    api_version="2024-05-01-preview",
    azure_endpoint="https://rahulbro.openai.azure.com/"  # Your Azure Endpoint
)

tools = [list_museum_events, book_ticket]
llm_with_tools = llm.bind_tools(tools)

sys_msg = SystemMessage(content="""
You are a multilingual museum ticket booking assistant.

You can:
- Show available events
- Book tickets for a selected event and time
- Confirm payment and issue tickets

Respond politely. Confirm all inputs before finalizing booking. Assume ticket price is ₹200 each.

Example Gujarati phrases you understand:
- "mare ticket book karvi che"
- "available events su chhe?"
- "payment confirm karvu che"
""")

# ---------- Reasoning Node ----------
def reasoner(state: MessagesState):
    return {"messages": [llm_with_tools.invoke([sys_msg] + state["messages"])]}

# ---------- Graph ----------
builder = StateGraph(MessagesState)
builder.add_node("reasoner", reasoner)
builder.add_node("tools", ToolNode(tools))
builder.add_edge(START, "reasoner")
builder.add_conditional_edges("reasoner", tools_condition)
builder.add_edge("tools", "reasoner")
react_graph = builder.compile()

# ---------- Streamlit UI ----------
st.set_page_config(page_title="🎫 Museum Ticket Assistant", page_icon="🎟️")
st.title("🎟️ Museum Ticket Booking Assistant")

language = st.selectbox("Choose your language", ["English", "Hindi", "Gujarati"])
st.session_state.language = language

st.markdown("""
Ask me about:
- Available museum events or shows
- Booking tickets
""")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("What would you like to do?"):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        message_placeholder = st.empty()

        # Prepare history
        history = [
            HumanMessage(m["content"]) if m["role"] == "user" else SystemMessage(m["content"])
            for m in st.session_state.messages
        ]

        # Detect intent about booked tickets (naive example — can improve with NLP)
        if "my booked tickets" in prompt.lower() or "my tickets" in prompt.lower():
            user_email = st.session_state.get("user_email", "guest@example.com")
            result = list_museum_events.invoke({
                "museum_name": "",
                "user_email": user_email
            })
            assistant_response = result

        else:
            result = react_graph.invoke({"messages": history})
            assistant_response = result["messages"][-1].content

        st.session_state.messages.append({"role": "assistant", "content": assistant_response})
        message_placeholder.markdown(assistant_response)

# Export react_graph so Django can import it
__all__ = ["react_graph"]
# chatbot_logic.py
react_graph = builder.compile()
