from fastapi import FastAPI, HTTPException, status
import os
import httpx
from dotenv import load_dotenv
from datetime import date
from db import weather_readings

load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

app = FastAPI()

@app.get("/")
def get_home():
    return {"message": "Checkout out the weather forecast for any city!"}

def fetch_weather_by_city(city: str):
    
    parameters = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    with httpx.Client() as client:
        weather_response = client.get(BASE_URL, params=parameters)

    if weather_response.status_code != 200:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="City not found")
    
    weather_data = weather_response.json()

    return {
        "city": weather_data["name"],
        "temperature": f"{weather_data["main"]["temp"]}°C",
        "description": weather_data["weather"][0]["description"],
        "date": date.today().strftime("%Y-%m-%d")
    }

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
    return {"message": f"Your note has been added to the journal."}

@app.get("/journal")
def get_user_journal():
    journal_entries = weather_readings.find().to_list()
    return {
        "journal_entries": list(map(replace_journal_id, journal_entries))
    }



