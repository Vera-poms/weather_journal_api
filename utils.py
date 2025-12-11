from datetime import date
import httpx
from fastapi import HTTPException, status
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def replace_weather_id(weather):
    weather["id"] = str(weather["_id"])
    del weather["_id"]
    return weather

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
        "country": weather_data["sys"]["country"],
        "city": city,
        "temperature": f"{weather_data["main"]["temp"]}°C",
        "description": weather_data["weather"][0]["description"],
        "date": date.today().strftime("%Y-%m-%d")
    }