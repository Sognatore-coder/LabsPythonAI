import requests

API_KEY = "8bdd5dff-5b7f-49e4-b5a8-54d771c3c8a7"

def find_southernmost(cities):
    min_lat = float('inf')
    southernmost = ""
    for city in cities:
        req = f"https://geocode-maps.yandex.ru/1.x/?apikey={API_KEY}&geocode={city}&format=json"
        data = requests.get(req).json()
        coord_str = data['response']['GeoObjectCollection']['featureMember'][0]['GeoObject']['Point']['pos']
        lat = float(coord_str.split()[1])
        if lat < min_lat:
            min_lat = lat
            southernmost = city
    return southernmost

cities_input = input("Введите города через запятую: ").split(",")
cities_input = [c.strip() for c in cities_input];
print(f"Самый южный: {find_southernmost(cities_input)}")