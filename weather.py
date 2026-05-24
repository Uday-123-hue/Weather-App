import requests

API_KEY = "b4be38873605fecc4e2312473d342f9b"  
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        main = data["main"]
        weather = data["weather"][0]
        print(f"\nCity: {city}")
        print(f"Temperature: {main['temp']}°C")
        print(f"Humidity: {main['humidity']}%")
        print(f"Condition: {weather['description'].title()}")
    else:
        print("City not found or API error!")

while True:
    print("\n--- Weather App ---")
    city = input("Enter city name (or 'exit' to quit): ")
    if city.lower() == "exit":
        print("Goodbye!")
        break
    get_weather(city)
