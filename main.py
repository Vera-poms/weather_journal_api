from fastapi import FastAPI
from db import weather_readings
from utils import fetch_weather_by_city, replace_weather_id



app = FastAPI(title="Weather Journal")

@app.get("/")
def get_home():
    return {"message": "Checkout out the weather forecast for any city!"}


def replace_journal_id(journal):
    journal["id"] = str(journal["_id"])
    del journal["_id"]
    return journal

@app.get("/weather/{city}")
def get_weather_by_city(city: str):
    return fetch_weather_by_city(city)


@app.post("/journal")
def add_user_journal(city: str, note: str):
    weather_by_user = fetch_weather_by_city(city)
    
    weather_readings.insert_one({"weather_by_user": weather_by_user, "note": note})
    return {"message": "Your note has been added to the journal."}

@app.get("/journal")
def get_user_journal():
<<<<<<< HEAD
    journal_entries = weather_readings.find().to_list()
    return {
        "journal_entries": list(map(replace_journal_id, journal_entries))
    }
=======
    journal_entries = list(weather_readings.find())
    return {"journal_entries": list(map(replace_weather_id, journal_entries))}
>>>>>>> 6e389f0ef23a4105a082f434990d098a76332156



