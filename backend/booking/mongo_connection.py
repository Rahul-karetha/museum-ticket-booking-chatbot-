from pymongo import MongoClient

# 🔹 Replace with your Atlas or local MongoDB URI
MONGO_URI = "mongodb://localhost:27017/museum_db"

client = MongoClient(MONGO_URI)
db = client["museum_db"]  # database name

# collections
museums_collection = db["museums"]
tickets_collection = db["tickets"]
events_collection = db["events"]
bookings_collection = db["bookings"]