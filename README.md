# 🌦 FastAPI Weather App

A modern, fast, and simple weather API built using **FastAPI** ⚡  
Fetches real-time weather data from [OpenWeatherMap](https://openweathermap.org/) with caching for improved performance.

---

## 📂 Project Structure
```
fastapi_weather/
│── services/
│   ├── cache_service.py     # Handles in-memory/Redis caching
│   ├── weather_service.py   # Fetches weather data from OpenWeatherMap API
│
│── .env                     # Environment variables (API key, configs)
│── city.txt                 # List of cities to query
│── main.py                  # FastAPI entry point
│── requirements.txt         # Python dependencies
```

---

## 🚀 Features
- **⚡ FastAPI** for ultra-fast performance
- **☁ Real-time Weather** data from OpenWeatherMap
- **🗂 City-based Query** support
- **🛠 Caching Layer** for faster repeated requests
- **🔑 Environment-based Config** (.env file)
- **🌍 Metric Units** (°C, m/s, etc.)

---

## 🛠 Setup & Installation

### 1️⃣ Clone the repository
```bash
git clone https://github.com/yourusername/fastapi_weather.git
cd fastapi_weather
```

### 2️⃣ Create & activate virtual environment
```bash
python -m venv venv
source venv/bin/activate    # For Linux/Mac
venv\Scripts\activate       # For Windows
```

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Configure Environment Variables
Create a `.env` file:
```env
API_KEY=your_openweathermap_api_key
CACHE_EXPIRY=300
```

### 5️⃣ Run the FastAPI Server
```bash
uvicorn main:app --reload
```

---

## 📡 API Endpoints

| Method | Endpoint         | Description |
|--------|-----------------|-------------|
| GET    | `/weather/{city}` | Get weather for a specific city |
| GET    | `/health`         | API health check |

---

## 📜 Example Request
```bash
curl http://127.0.0.1:8000/weather/Delhi
```

**Example Response:**
```json
{
    "city": "Delhi",
    "temperature": 28.3,
    "description": "overcast clouds",
    "humidity": 77,
    "wind_speed": 4.19
}
```

---

## 🏗 Architecture Diagram

![FastAPI Weather Architecture](fastapi_weather_architecture.png)

---

## 🎯 Future Improvements
- Add **7-day forecast** support
- Integrate **Redis** for persistent caching
- Support **multiple weather providers**

---

## 📄 License
This project is licensed under the MIT License.

---

🌟 *Made with ❤️ using FastAPI*