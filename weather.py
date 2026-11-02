import requests

def get_weather(location):
    geo = requests.get("https://geocoding-api.open-meteo.com/v1/search", params={"name": location, "count": 1}).json()
    place = geo["results"][0]
    
    forecast = requests.get("https://api.open-meteo.com/v1/forecast", params={
        "latitude": place["latitude"], 
        "longitude": place["longitude"], 
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max",
        "timezone": "auto"
    }).json()
    
    daily = forecast["daily"]
    days = []
    
    for i in range(len(daily["time"])):
        days.append({
            "date": daily["time"][i],
            "max_temp": daily["temperature_2m_max"][i],
            "min_temp": daily["temperature_2m_min"][i],
            "rain_chance": daily["precipitation_probability_max"][i]
        })
    
    # print(days)
    return days