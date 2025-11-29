from pyscript import document, display
weather_today = {
    "location": "Manila",
    "temperature_c": 32,
    "humidity": 78,
    "condition": "Sunny"
}

print("Entire Dictionary:")
print("location :", weather_today["location"])
print("temperature_c :", weather_today["temperature_c"])
print("humidity :", weather_today["humidity"])
print("condition :", weather_today["condition"])

print("\nTemperature:")
print(weather_today["temperature_c"], "°C")

weather_today["condition"] = "Cloudy"
print("\nCondition updated:")
print(weather_today["condition"])

weather_today["heat_index"] = 38

print("\nUpdated Dictionary:")
print("location :", weather_today["location"])
print("temperature_c :", weather_today["temperature_c"])
print("humidity :", weather_today["humidity"])
print("condition :", weather_today["condition"])
print("heat_index :", weather_today["heat_index"])
