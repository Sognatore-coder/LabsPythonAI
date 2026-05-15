import requests
import os


points = [
    "86.060031,55.344071",   # ЖД Вокзал
    "86.125306,55.388663",   # Кардиоцентр
    "86.071968,55.375441",   # Красная Горка
    "86.078411,55.343686"    # Парк Ангелов
]

pt = "~".join(points)

url = f"https://static-maps.yandex.ru/1.x/?ll=86.10,55.36&spn=0.05,0.05&l=map&pt={pt}"

save_dir = r"D:\LabsPython\Lab8\WorkTheApiPython\task7"
os.makedirs(save_dir, exist_ok=True)
file_path = os.path.join(save_dir, "kemerovo_map.png")

response = requests.get(url)
if response.status_code == 200:
    with open(file_path, "wb") as f:
        f.write(response.content)
    print(f"Карта сохранена: {file_path}")
else:
    print(f"Ошибка {response.status_code}: {response.text}")