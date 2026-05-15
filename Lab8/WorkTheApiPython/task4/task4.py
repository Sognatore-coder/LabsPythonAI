import requests

API_KEY = "8bdd5dff-5b7f-49e4-b5a8-54d771c3c8a7"
cities = ["Барнаул", "Мелеуз", "Йошкар-Ола"]

for city in cities:
    url = f"https://geocode-maps.yandex.ru/v1?apikey={API_KEY}&geocode={city}&format=json"
    data = requests.get(url).json()
    components = data["response"]["GeoObjectCollection"]["featureMember"][0]["GeoObject"]["metaDataProperty"]["GeocoderMetaData"]["Address"]["Components"]
    oblast = next((c["name"] for c in components if c["kind"] == "province"), "Не найдено")
    print(f"{city}: {oblast}")