import os
import httpx
from datetime import datetime
from typing import Dict

OPENWEATHER_API_KEY = os.getenv('OPENWEATHER_API_KEY', 'REPLACE_ME')

async def fetch_weather_by_latlon(lat: float, lon: float) -> Dict:
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={OPENWEATHER_API_KEY}&units=metric"
    async with httpx.AsyncClient() as client:
        r = await client.get(url, timeout=20)
        data = r.json()
    # extract rainfall (last 1h or 3h) and other fields
    rainfall = 0.0
    if 'rain' in data:
        rainfall = data['rain'].get('1h') or data['rain'].get('3h') or 0.0
    return {
        'rainfall_mm': rainfall,
        'temp': data.get('main', {}).get('temp'),
        'humidity': data.get('main', {}).get('humidity'),
        'wind_speed': data.get('wind', {}).get('speed')
    }

# Mock river API - replace with CWC or actual endpoint if available
async def fetch_river_level(lat: float, lon: float) -> Dict:
    # For prototype, we simulate based on lat/lon or random
    # Replace with real API call
    import random
    level = round(2 + random.random() * 6, 2)  # 2m to 8m
    return {'river_level_m': level}

async def ingest_location(location_name: str, lat: float, lon: float) -> dict:
    weather = await fetch_weather_by_latlon(lat, lon)
    river = await fetch_river_level(lat, lon)
    rec = {
        'location': location_name,
        'lat': lat,
        'lon': lon,
        'rainfall_mm': weather['rainfall_mm'],
        'river_level': river['river_level_m'],
        'timestamp': datetime.utcnow().isoformat()
    }
    return rec