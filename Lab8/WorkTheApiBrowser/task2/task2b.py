import requests

API_KEY = "8bdd5dff-5b7f-49e4-b5a8-54d771c3c8a7"
cities = ["Кемерово", "Торонто"]

coordinates = {}
for city in cities:
    url = f"https://geocode-maps.yandex.ru/v1?apikey={API_KEY}&geocode={city}&format=json"
    data = requests.get(url).json()
    pos = data["response"]["GeoObjectCollection"]["featureMember"][0]["GeoObject"]["Point"]["pos"]
    lon, lat = map(float, pos.split())
    coordinates[city] = lat

southern_city = min(coordinates, key=coordinates.get)
print(f"Южнее: {southern_city}")