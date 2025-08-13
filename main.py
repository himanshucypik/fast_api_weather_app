from fastapi import FastAPI, Query
import requests
import redis
import json
import os

app = FastAPI()

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "0c8e8dd6ef5718b7d7293d4e4327512c")
OPENWEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"

# Redis client
r = redis.Redis(host="localhost", port=6379, db=0, decode_responses=True)

@app.get("/weather")
def get_weather(city: str = Query(..., description="City name")):
	# Clean the city name
	city = city.strip().strip('"').strip("'")

	cache_key = f"weather:{city.lower()}"

	# Check cache
	if r.exists(cache_key):
		return json.loads(r.get(cache_key))

	# Fetch from API
	response = requests.get(
		OPENWEATHER_URL,
		params={"q": city, "appid": OPENWEATHER_API_KEY, "units": "metric"}
	)
	print("API Response:", response.status_code, response.text)  # Debug

	if response.status_code != 200:
		return {"error": "City not found!"}

	data = response.json()
	weather_info = {
		"city": data["name"],
		"temp": data["main"]["temp"],
		"description": data["weather"][0]["description"]
	}

	# Store in cache for 10 mins
	r.setex(cache_key, 600, json.dumps(weather_info))

	return weather_info
