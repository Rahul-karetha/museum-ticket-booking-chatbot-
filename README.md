# 🎟️ Museum Ticket Booking Assistant  

An AI-powered museum ticket booking assistant built with **Django**, **MongoDB**, **LangGraph**, and **Streamlit**.  
The project allows users to explore museums, view upcoming events, book tickets, and generate QR-code based e-tickets.  
It also includes a chatbot assistant that supports multiple languages (English, Hindi, Gujarati) for natural interaction.  

---

## 🚀 Features  

### 👨‍💻 User Features  
- **User Authentication**  
  - Registration & Login using Django’s built-in authentication (SQLite).  
- **Explore Museums & Events**  
  - Browse museums and their events from MongoDB.  
- **Book Tickets**  
  - Book tickets directly via UI or the AI chatbot.  
- **QR Code E-Tickets**  
  - Each confirmed booking generates a unique QR code.  
  - QR tickets are displayed in the **Your Tickets** section.  
- **Chatbot Assistant**  
  - Ask in English, Hindi, or Gujarati.  
  - Get available events, book tickets, and fetch your bookings.  

### 🛠️ Admin Features  
- **Django Admin Panel** (SQL-based login for admins).  
- Manage users, museum events, and seat availability.  
- Update museum information and linked events.  

### 💾 Tech Stack  
- **Backend**: Django (Python)  
- **Database**:  
  - **SQLite** → User/Admin authentication  
  - **MongoDB** → Museums, Events, and Bookings  
- **AI Chatbot**:  
  - LangGraph + Azure OpenAI (GPT-4o)  
  - Multi-language support  
- **Frontend**:  
  - Django templates (HTML, CSS, JS)  
  - Streamlit interface for chatbot  
- **Utilities**: QR code generation (`qrcode` + `Pillow`)  

---

## 📂 Project Structure

```bash
museum-chatbot-project/
│
├── backend/                     # Django backend
│   ├── backend/                 # Django project configuration
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   │
│   ├── booking/                 # Main Django app
│   │   ├── static/              # Static assets
│   │   ├── templates/booking/   # HTML templates
│   │   ├── views.py             # Django views
│   │   ├── urls.py              # App routes
│   │   ├── models.py            # SQL models
│   │   ├── mongo_connection.py  # MongoDB connection
│   │   └── chatbot_logic.py     # Streamlit chatbot
│   │
│   ├── db.sqlite3               # SQLite database
│   └── manage.py
|   |__ seed_museums.py          #for mongodb 
│
├── docs/                        # Documentation & screenshots
├── requirements.txt             # Python dependencies
├── README.md                    # Documentation
└── venv/                        # Virtual environment (ignored in git)
```

---

## ⚙️ Installation  

### 1️⃣ Clone the Repository  
```bash
git clone https://github.com/KevalParmar75/mp1.git
cd museum-ticket-assistant

2️⃣ Create Virtual Environment
bash
Copy code
python -m venv venv
source venv/bin/activate   # Linux / macOS
venv\Scripts\activate      # Windows

3️⃣ Install Dependencies
bash
Copy code
pip install -r requirements.txt

4️⃣ Setup MongoDB
-Install MongoDB and run it locally

-Create collections: museums, events, bookings

-Insert sample museum + event documents

5️⃣ Run Django Server
python manage.py migrate
python manage.py runserver

6️⃣ Run Chatbot (Streamlit)
streamlit run backend/booking/chatbot_logic.py


ini
Copy code
AZURE_OPENAI_API_KEY=your_api_key
AZURE_OPENAI_ENDPOINT=https://your-endpoint.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT=gpt-4o
```

## 📜 Roadmap

- ✅ User authentication  
- ✅ Explore museums & events  
- ✅ Ticket booking with QR generation  
- ✅ Multi-language chatbot assistant  
- ⏳ Payment integration (UPI, Stripe, etc.) — *planned for future enhancements*  
- 🚀 Deploy on cloud (Azure / AWS / Heroku)  

---

## 🤝 Contributing

1. 🍴 Fork this repo  
2. 🌿 Create a new branch: `feature-new`  
3. 💾 Commit your changes  
4. 📤 Push the branch  
5. 🔄 Open a Pull Request  

---

## 👨‍🏫 Authors

- **Keval Parmar** — Developer & Maintainer  

---

## 📜 License

This project is licensed under the **MIT License**.  
See the [LICENSE](LICENSE) file for details.
