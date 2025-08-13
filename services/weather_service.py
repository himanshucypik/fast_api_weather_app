import requests
import os

API_KEY = os.getenv("OPENWEATHER_API_KEY", "0c8e8dd6ef5718b7d7293d4e4327512c")
BASE_URL = "http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"


def get_weather(city: str):
	params = {
		"q": city,
		"appid": API_KEY,
		"units": "metric"
	}
	response = requests.get(BASE_URL, params=params)

	# Debug: Print raw response
	print("API Response:", response.status_code, response.text)

	if response.status_code != 200:
		return {"error": "City not found!"}

	data = response.json()
	return {
		"city": data["name"],
		"temperature": data["main"]["temp"],
		"weather": data["weather"][0]["description"]
	}
