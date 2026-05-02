import requests

def obtener_clima(ciudad):
    url_geo = f"https://geocoding-api.open-meteo.com/v1/search?name={ciudad}&count=1"
    geo_data = requests.get(url_geo).json()
    
    if "results" not in geo_data:
        return 0.05, 0.001

    lat = geo_data["results"][0]["latitude"]
    lon = geo_data["results"][0]["longitude"]

    url_weather = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,wind_speed_10m"
    weather_data = requests.get(url_weather).json()

    viento = weather_data["current"]["wind_speed_10m"]
    humedad = weather_data["current"]["relative_humidity_2m"]
    temp = weather_data["current"]["temperature_2m"]

    p = 0.05
    f = 0.001

    if viento > 30:
        p = p - 0.02
    if humedad > 70:
        p = p + 0.02
        f = f + 0.001
    if temp > 35:
        f = f + 0.002

    if p < 0: p = 0
    if f < 0: f = 0

    return p, f