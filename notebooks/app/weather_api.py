import requests

API_KEY = "ce80bcdb5f2891b9f6bdb33743e4565f"
city = "Bhubaneswar"

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

response = requests.get(url)

data = response.json()

# STEP 4: Extract useful features
temp = data['main']['temp']
humidity = data['main']['humidity']
pressure = data['main']['pressure']
wind_speed = data['wind']['speed']

print("Temperature:", temp)
print("Humidity:", humidity)
print("Pressure:", pressure)
print("Wind Speed:", wind_speed)