import requests
import os

API_KEY = "0c0e6e93-7a41-4fde-97b8-7449273ada4a"

route_points = [
    "86.19138,55.36373",   # Кемерово
    "86.16094,54.65675",   # Ленинск-Кузнецкий
    "87.10618,53.76240",   # Новокузнецк
    "87.96449,52.93458"    # Шерегеш
]

pl_coords = ",".join(route_points)

pl = f"c:FF0000FF,w:5,{pl_coords}"

url = f"https://static-maps.yandex.ru/v1?pl={pl}&l=map&apikey={API_KEY}"


save_dir = r"D:\LabsPython\Lab8\WorkTheApiPython\task8"
os.makedirs(save_dir, exist_ok=True)
file_path = os.path.join(save_dir, "kuzbass_route.png")

response = requests.get(url)
if response.status_code == 200:
    with open(file_path, "wb") as f:
        f.write(response.content)
    print(f"Карта сохранена: {file_path}")
else:
    print(f"Ошибка {response.status_code}: {response.text}")