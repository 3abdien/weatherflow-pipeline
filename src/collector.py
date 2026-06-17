import requests
import datetime
import os
import sys

from models import get_db
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.models import get_db, DB_PATH
CITIES = [
    {"name": "Cairo",    "country": "Egypt",   "lat": 30.06, "lon": 31.25},
    {"name": "London",   "country": "UK",       "lat": 51.51, "lon": -0.13},
    {"name": "New York", "country": "USA",      "lat": 40.71, "lon": -74.01},
    {"name": "Dubai",    "country": "UAE",      "lat": 25.20, "lon": 55.27},
]
def weather_condition(code):
    """Map weather code to condition."""
    if code == 0:
        return "Clear"
    elif code in [1, 2, 3]:
        return "Partly Cloudy"
    elif code in [45, 48]:
        return "Fog"
    elif code in [51, 53, 55]:
        return "Drizzle"
    elif code in [61, 63, 65]:
        return "Rain"
    elif code in [71, 73, 75]:
        return "Snow"
    elif code in [80, 81, 82]:
        return "Rain Showers"
    elif code in [95, 96, 99]:
        return "Thunderstorm"
    else:
        return "Unknown"
def fetch_weather(city):
    url = (f"https://api.open-meteo.com/v1/forecast"f"?latitude={city['lat']}&longitude={city['lon']}"f"&current_weather=true")
    response = requests.get(url)
    data = response.json()
    weather = data["current_weather"]
    return {
        "city": city["name"],
        "country": city["country"],
        "timestamp": datetime.datetime.now().isoformat(),
        "temperature": weather["temperature"],
        "windspeed": weather["windspeed"],
        "weathercode": weather["weathercode"],
        "condition": weather_condition(weather["weathercode"])
    }
def save_weather(data):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO weather_data (city, country, timestamp, temperature, windspeed, weathercode, condition)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (data["city"], data["country"], data["timestamp"], data["temperature"],
          data["windspeed"], data["weathercode"], data["condition"]))
    conn.commit()
    conn.close()
def collect_all():
    """Fetch and save weather for all cities."""
    for city in CITIES:
        try:
            print(f"  Fetching {city['name']}...")
            weather_data = fetch_weather(city)
            save_weather(weather_data)
            print(f"   {weather_data['city']:10} | {weather_data['temperature']}°C | {weather_data['condition']}")
        except Exception as e:
            import traceback
            traceback.print_exc()
    print("Pipeline run complete.")
if __name__ == "__main__":    
        collect_all()