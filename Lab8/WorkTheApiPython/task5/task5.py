import requests

API_KEY = "8bdd5dff-5b7f-49e4-b5a8-54d771c3c8a7"

request = f"https://geocode-maps.yandex.ru/1.x/?apikey={API_KEY}&geocode=Петровка, 38&format=json"
data = requests.get(request).json()
postal_code = data['response']['GeoObjectCollection']['featureMember'][0]['GeoObject']['metaDataProperty']['GeocoderMetaData']['Address']['postal_code']
print(f"Индекс: {postal_code}")