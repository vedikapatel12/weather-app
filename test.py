from weather import get_weather

city = input("Enter city: ")

weather = get_weather(city)

if weather:
    print(weather)
else:
    print("City not found!")