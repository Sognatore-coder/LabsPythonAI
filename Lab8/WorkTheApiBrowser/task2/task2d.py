import requests

API_KEY = "8bdd5dff-5b7f-49e4-b5a8-54d771c3c8a7"
address = "Кемерово, Красная улица, 6"

url = f"https://geocode-maps.yandex.ru/v1?apikey={API_KEY}&geocode={address}&format=json"
data = requests.get(url).json()
postal_code = data["response"]["GeoObjectCollection"]["featureMember"][0]["GeoObject"]["metaDataProperty"]["GeocoderMetaData"]["Address"]["postal_code"]
print(f"Почтовый индекс КемГУ: {postal_code}")