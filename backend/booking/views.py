from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
import json
from bson import ObjectId
from django.shortcuts import render, redirect, get_object_or_404
from django.http import Http404
from langchain_core.messages import HumanMessage
from .mongo_connection import museums_collection, tickets_collection, events_collection
from .chatbot_logic import react_graph  # ✅ Ensure this exists
import qrcode
from io import BytesIO
import base64

# ✅ Home page
@login_required(login_url='/login/')
def homepage(request):
    if not request.user.is_authenticated:
        return redirect('login')
    return render(request, 'booking/home.html')

# ✅ Login View
def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            user = User.objects.get(email=email)
            username = user.username  # Django uses `username` internally
            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)

                # 🔹 Redirect staff or superusers to Django admin
                if user.is_staff or user.is_superuser:
                    return redirect('/admin/')  # direct Django admin panel

                # 🔹 Normal users go to home
                return redirect('home')
            else:
                messages.error(request, "Invalid credentials.")
        except User.DoesNotExist:
            messages.error(request, "User not found.")

    return render(request, 'booking/login.html')

# ✅ Register View
def register_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
        else:
            username = email.split('@')[0]  # Use part of email as username
            user = User.objects.create_user(username=username, email=email, password=password)
            login(request, user)
            return redirect('home')

    return render(request, 'booking/register.html')

def explore(request):
    # For now we’ll just pass dummy data
    museums = list(museums_collection.find({}))

    for museum in museums:
        museum_events = list(events_collection.find({"museum_id": museum["_id"]}))
        for e in museum_events:
            e["id"] = str(e["_id"])  # ✅ rename _id → id
            del e["_id"]  # remove old _id to avoid conflicts
        museum["events"] = museum_events
        museum["id"] = str(museum["_id"])  # also rename museum id
        del museum["_id"]

    return render(request, "booking/explore.html", {"museums": museums})

def museum_detail(request, museum_id):
    museum = museums_collection.find_one({"_id": ObjectId(museum_id)})
    if not museum:
        raise Http404("Museum not found")

    # Fetch events for this museum
    events = list(events_collection.find({"museum_id": ObjectId(museum_id)}))
    for e in events:
        e["id"] = str(e["_id"])
        del e["_id"]

    museum["id"] = str(museum["_id"])
    del museum["_id"]

    return render(request, "booking/museum_detail.html", {"museum": museum, "events": events})

def your_tickets(request):
    # In future: filter tickets for the logged-in user
    user_email = request.user.email
    tickets = list(tickets_collection.find({"user_email": user_email}, {"_id": 0}))
    return render(request, "booking/your_tickets.html", {"tickets": tickets})

def generate_ticket_qr(data: str) -> str:
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")

    buffer = BytesIO()
    img.save(buffer, format="PNG")
    encoded = base64.b64encode(buffer.getvalue()).decode()
    return encoded

tickets = list(tickets_collection.find({"qr_code": {"$exists": False}}))
for ticket in tickets:
    qr_content = f"User: {ticket['user_email']}\nEvent: {ticket['event']}\nMuseum: {ticket['museum']}\nDate: {ticket['date']}\nQuantity: {ticket['quantity']}"
    qr_code_base64 = generate_ticket_qr(qr_content)

    tickets_collection.update_one(
        {"_id": ticket["_id"]},
        {"$set": {"qr_code": qr_code_base64}}
    )

print(f"Updated {len(tickets)} tickets with QR codes.")

def book_ticket(request, event_id):
    # Fetch event from events collection
    event = events_collection.find_one({"_id": ObjectId(event_id)})
    if not event:
        raise Http404("Event not found")

    # Fetch the related museum
    museum = museums_collection.find_one({"_id": ObjectId(event["museum_id"])})
    if not museum:
        raise Http404("Museum not found")

    if request.method == "POST":
        quantity = int(request.POST.get("count", 1))
        user_email = request.user.email if request.user.is_authenticated else request.POST.get("email")

        # Seat availability check
        if event["available_seats"] < quantity:
            messages.error(request, "Not enough seats available.")
            return redirect("explore")

        # Reduce seats in events collection
        events_collection.update_one(
            {"_id": ObjectId(event_id)},
            {"$inc": {"available_seats": -quantity}}
        )

        # Prepare QR code content
        qr_content = f"User: {user_email}\nEvent: {event['name']}\nMuseum: {museum['name']}\nDate: {event['date']}\nQuantity: {quantity}"
        qr_code_base64 = generate_ticket_qr(qr_content)

        # Save ticket in MongoDB
        tickets_collection.insert_one({
            "user_email": user_email,
            "museum": museum["name"],
            "location": museum["location"],
            "event": event["name"],
            "date": event["date"],
            "price": event["price"],
            "quantity": quantity,
            "qr_code": qr_code_base64,
        })

        messages.success(request, "Ticket booked successfully!")
        return redirect("your_tickets")

    # Pass event + museum details to template
    event_details = {
        "id": str(event["_id"]),
        "name": event["name"],
        "museum_name": museum["name"],
        "location": museum["location"],
        "date": event["date"],
        "price": event["price"],
        "available_seats": event["available_seats"],
        "total_seats": event["total_seats"],
    }

    return render(request, "booking/book_ticket.html", {"event": event_details})

@login_required(login_url='/login/')
def clear_user_tickets(request):
    user_email = request.user.email
    tickets_collection.delete_many({"user_email": user_email})
    messages.success(request, "All your tickets have been cleared!")
    return redirect('your_tickets')

# ✅ Logout View
def logout_view(request):
    logout(request)
    return redirect('login')

# ✅ Chatbot POST API
@csrf_exempt
@login_required(login_url='/login/')
def chatbot_view(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            prompt = data.get("message", "")

            if not prompt:
                return JsonResponse({"error": "Missing 'message' in request."}, status=400)

            # Inject the user email as a special system message
            user_email = request.user.email
            user_info_msg = SystemMessage(content=f"user_email: {user_email}")

            result = react_graph.invoke({
                "messages": [user_info_msg, HumanMessage(content=prompt)]
            })

            reply = result["messages"][-1].content

            return JsonResponse({"reply": reply})
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"detail": "Only POST requests allowed."}, status=405)

def register_admin(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('register_admin')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.is_staff = True  # gives access to Django admin panel
        user.save()

        messages.success(request, 'Museum admin account created successfully!')
        return redirect('login')

    return render(request, 'booking/register_admin.html')