from pymongo import MongoClient
from datetime import datetime

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["museum_db"]

# Collections
museums = db["museums"]
events = db["events"]

# Clear existing data
museums.delete_many({})
events.delete_many({})

# Museums and Events Data
museums_with_events = [
    {
        "name": "National Museum",
        "location": "New Delhi, India",
        "events": [
            {"name": "Ancient India Gallery Tour", "date": datetime(2025, 9, 10, 10, 0)},
            {"name": "Miniature Paintings Workshop", "date": datetime(2025, 9, 12, 14, 0)},
        ],
    },
    {
        "name": "Indian Museum",
        "location": "Kolkata, India",
        "events": [
            {"name": "Mummy Exhibit Guided Talk", "date": datetime(2025, 9, 15, 11, 0)},
            {"name": "Stromatolite Fossil Display", "date": datetime(2025, 9, 17, 13, 0)},
        ],
    },
    {
        "name": "Salar Jung Museum",
        "location": "Hyderabad, India",
        "events": [
            {"name": "Miniature Painting Showcase", "date": datetime(2025, 9, 20, 15, 0)},
            {"name": "Textile Archive Viewing", "date": datetime(2025, 9, 22, 16, 0)},
        ],
    },
    {
        "name": "Chhatrapati Shivaji Maharaj Vastu Sangrahalaya",
        "location": "Mumbai, India",
        "events": [
            {"name": "Indus Valley Civilization Tour", "date": datetime(2025, 9, 18, 11, 0)},
            {"name": "Natural History Live Talk", "date": datetime(2025, 9, 21, 14, 0)},
        ],
    },
    {
        "name": "Victoria Memorial Hall",
        "location": "Kolkata, India",
        "events": [
            {"name": "Raj Era Photography", "date": datetime(2025, 10, 1, 10, 30)},
            {"name": "Statue Conservation Workshop", "date": datetime(2025, 10, 3, 13, 0)},
        ],
    },
    {
        "name": "Dr. Bhau Daji Lad Museum",
        "location": "Mumbai, India",
        "events": [
            {"name": "Antique Crafts Demo", "date": datetime(2025, 9, 25, 11, 0)},
            {"name": "Historical Mumbai Tour", "date": datetime(2025, 9, 27, 15, 0)},
        ],
    },
    {
        "name": "Government Museum",
        "location": "Chennai, India",
        "events": [
            {"name": "Roman Coins Exhibit", "date": datetime(2025, 10, 5, 12, 0)},
            {"name": "Bronze Idol Legends", "date": datetime(2025, 10, 7, 16, 0)},
        ],
    },
    {
        "name": "Baroda Museum & Picture Gallery",
        "location": "Vadodara, India",
        "events": [
            {"name": "Turner Landscape Gallery", "date": datetime(2025, 9, 30, 14, 0)},
            {"name": "Egyptian Mummies Exhibit", "date": datetime(2025, 10, 2, 11, 0)},
        ],
    },
    {
        "name": "Shankar’s International Dolls Museum",
        "location": "Delhi, India",
        "events": [
            {"name": "Global Dolls Tour", "date": datetime(2025, 9, 28, 10, 0)},
            {"name": "Embassy Donation Showcase", "date": datetime(2025, 9, 30, 13, 0)},
        ],
    },
    {
        "name": "National Museum of Indian Cinema",
        "location": "Mumbai, India",
        "events": [
            {"name": "Vintage Camera Show", "date": datetime(2025, 10, 10, 11, 0)},
            {"name": "Bollywood Props Live Session", "date": datetime(2025, 10, 12, 15, 0)},
        ],
    },
    {
        "name": "DakshinaChitra",
        "location": "Chennai, India",
        "events": [
            {"name": "Traditional Architecture Tour", "date": datetime(2025, 10, 15, 10, 0)},
            {"name": "Craft Bazaar & Demos", "date": datetime(2025, 10, 16, 14, 0)},
        ],
    },
    {
        "name": "Jawahar Toy Museum",
        "location": "Pondicherry, India",
        "events": [
            {"name": "Folk Toy Workshop", "date": datetime(2025, 9, 19, 11, 0)},
            {"name": "Toy History Seminar", "date": datetime(2025, 9, 21, 15, 0)},
        ],
    },
    {
        "name": "Rail Museum",
        "location": "New Delhi, India",
        "events": [
            {"name": "Vintage Train Tour", "date": datetime(2025, 9, 23, 10, 0)},
            {"name": "Mini Rail Rides for Kids", "date": datetime(2025, 9, 24, 13, 0)},
        ],
    },
    {
        "name": "Human Brain Museum",
        "location": "Bangalore, India",
        "events": [
            {"name": "Neurology Lecture", "date": datetime(2025, 10, 1, 14, 0)},
            {"name": "Brain Anatomy Interactive", "date": datetime(2025, 10, 3, 11, 0)},
        ],
    },
    {
        "name": "Indian Museum of Science and Technology",
        "location": "Kolkata, India",
        "events": [
            {"name": "Robotics Live Demo", "date": datetime(2025, 10, 5, 12, 0)},
            {"name": "Astronomy Night Talk", "date": datetime(2025, 10, 6, 16, 0)},
        ],
    },
    {
        "name": "Digital Museum of India",
        "location": "Delhi, India",
        "events": [
            {"name": "Virtual Reality Heritage Tour", "date": datetime(2025, 10, 10, 11, 0)},
            {"name": "AI in Museums Talk", "date": datetime(2025, 10, 12, 14, 0)},
        ],
    },
    {
        "name": "State Craft Museum",
        "location": "Jaipur, India",
        "events": [
            {"name": "Rajasthan Craft Live Demo", "date": datetime(2025, 10, 15, 10, 0)},
            {"name": "Local Textile Workshop", "date": datetime(2025, 10, 16, 15, 0)},
        ],
    },
    {
        "name": "Himalayan Folk Museum",
        "location": "Shimla, India",
        "events": [
            {"name": "Mountain Heritage Exhibit", "date": datetime(2025, 10, 20, 11, 0)},
            {"name": "Folk Music Evening", "date": datetime(2025, 10, 21, 17, 0)},
        ],
    },
    {
        "name": "Local History Museum",
        "location": "Varanasi, India",
        "events": [
            {"name": "Ganga Rituals Artifacts Tour", "date": datetime(2025, 10, 25, 9, 0)},
            {"name": "Banarasi Weave Demo", "date": datetime(2025, 10, 26, 14, 0)},
        ],
    },
]

# Insert museums and events
for museum in museums_with_events:
    museum_doc = {"name": museum["name"], "location": museum["location"]}
    m_id = museums.insert_one(museum_doc).inserted_id

    for ev in museum["events"]:
        ev_doc = {
            "museum_id": m_id,
            "museum_name": museum["name"],
            "name": ev["name"],
            "date": ev["date"],
            "price": 150,  # default price
            "total_seats": 100,
            "available_seats": 100,
        }
        events.insert_one(ev_doc)

print("✅ Museums and events seeded successfully!")
