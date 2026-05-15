import requests
import os
import math

points = [
    (86.19138, 55.36373),   # Кемерово
    (86.16094, 54.65675),   # Ленинск-Кузнецкий
    (87.10618, 53.76240),   # Новокузнецк
    (87.96449, 52.93458)    # Шерегеш
]

def haversine(lon1, lat1, lon2, lat2):
    # расстояние между двумя точками на сфере (формула гаверсинуса)
    R = 6371  # Радиус Земли
    lon1, lat1, lon2, lat2 = map(math.radians, [lon1, lat1, lon2, lat2])
    dlon = lon2 - lon1
    dlat = lat2 - lat1
    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a))
    return R * c

total_distance = 0
for i in range(len(points) - 1):
    lon1, lat1 = points[i]
    lon2, lat2 = points[i+1]
    dist = haversine(lon1, lat1, lon2, lat2)
    total_distance += dist
    print(f"Участок {i+1}: {dist:.2f} км")

print(f"\nОбщая длина пути: {total_distance:.2f} км")


mid_index = len(points) // 2
if len(points) % 2 == 0:
    # если чётное количество точек — берём середину между двумя центральными
    lon1, lat1 = points[mid_index - 1]
    lon2, lat2 = points[mid_index]
    mid_lon = (lon1 + lon2) / 2
    mid_lat = (lat1 + lat2) / 2
else:
    # если нечётное — берём центральную точку
    mid_lon, mid_lat = points[mid_index]


pl_coords = ",".join([f"{lon},{lat}" for lon, lat in points])
pl = f"c:FF0000FF,w:5,{pl_coords}"
pt = f"{mid_lon},{mid_lat},pm2rdm"

url = f"https://static-maps.yandex.ru/1.x/?pl={pl}&pt={pt}&l=map"

save_dir = r"D:\LabsPython\Lab8\WorkTheApiPython\task10"
os.makedirs(save_dir, exist_ok=True)
file_path = os.path.join(save_dir, "route_map.png")

response = requests.get(url)
if response.status_code == 200:
    with open(file_path, "wb") as f:
        f.write(response.content)
    print(f"\nКарта сохранена: {file_path}")
else:
    print(f"\nОшибка {response.status_code}: {response.text}")