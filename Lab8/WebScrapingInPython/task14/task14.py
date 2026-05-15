import requests
from bs4 import BeautifulSoup

tags_input = input("Введите теги через пробел: ").split()
base_url = 'https://quotes.toscrape.com/tag/'
for tag in tags_input:
    print(f"\n--- Тег: {tag} ---")
    url = f"{base_url}{tag}/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    quotes = soup.select('.quote')
    if not quotes:
        print("Цитат не найдено")
    for quote in quotes:
        text = quote.select('.text')[0].text
        author = quote.select('.author')[0].text
        print(f"«{text}» — {author}")