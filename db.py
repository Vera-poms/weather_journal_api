from dotenv import load_dotenv
import os
from pymongo import MongoClient

load_dotenv()

mongo_client = MongoClient(os.getenv("MONGO_URI"))

try:
    print(mongo_client.list_database_names())
except Exception as e:
    print("connection failed", e)

weather_db = mongo_client["weather_db"]


# Pick a connection to operate on
weather_readings = weather_db["weather_forecast"]
user_journal = weather_db["journal"]

