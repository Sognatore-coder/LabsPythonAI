import requests

API_KEY = '8bdd5dff-5b7f-49e4-b5a8-54d771c3c8a7'
geocoder_request = f"https://geocode-maps.yandex.ru/1.x/?apikey={API_KEY}&geocode=Красная пл-дь, 1, Москва&format=json"
response = requests.get(geocoder_request).json()

try:
    geo_object = response['response']['GeoObjectCollection']['featureMember'][0]['GeoObject']
    address = geo_object['metaDataProperty']['GeocoderMetaData']['text']
    coords = geo_object['Point']['pos'].split()
    print(f"Адрес: {address}")
    print(f"Координаты: {coords[1]}, {coords[0]}") # широта, долгота
except:
    print("Ошибка получения данных")