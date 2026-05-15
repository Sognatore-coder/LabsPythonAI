import requests
import os

url = f"https://static-maps.yandex.ru/1.x/?ll=133.5,-25.0&spn=40.0,30.0&l=sat"

save_dir = r"D:\LabsPython\Lab8\WorkTheApiPython\task6"
os.makedirs(save_dir, exist_ok=True)
file_path = os.path.join(save_dir, "australia.png")

response = requests.get(url)
if response.status_code == 200:
    with open(file_path, "wb") as f:
        f.write(response.content)
    print(f"Снимок Австралии сохранён: {file_path}")
else:
    print(f"Ошибка {response.status_code}: не удалось загрузить изображение")