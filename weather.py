import requests
from config import API_KEY
from voice import speak, listen
from utils import normalize

def geocode_city(city):
    q = normalize(city)
    url = f"http://api.openweathermap.org/geo/1.0/direct?q={q}&limit=1&appid={API_KEY}"
    data = requests.get(url).json()
    if isinstance(data, list) and data:
        return data[0]['lat'], data[0]['lon'], data[0]['name']
    return None, None, None

def get_weather():
    speak("Bạn muốn xem thời tiết ở đâu?")
    city = listen()
    if not city:
        speak("Không nghe rõ tên thành phố.")
        return

    lat, lon, proper_name = geocode_city(city)
    if lat is None:
        speak(f"Không tìm thấy thành phố '{city}'.")
        return

    url = (
        f"https://api.openweathermap.org/data/2.5/weather?"
        f"lat={lat}&lon={lon}&appid={API_KEY}&units=metric&lang=vi"
    )
    res = requests.get(url).json()
    if res.get("cod") == 200:
        temp = res["main"]["temp"]
        desc = res["weather"][0]["description"]
        speak(f"Nhiệt độ hiện tại ở {proper_name} là {temp}°C, trời {desc}.")
    else:
        speak("Không lấy được dữ liệu thời tiết.")
