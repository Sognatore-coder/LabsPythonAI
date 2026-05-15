from collections import Counter
import requests
from bs4 import BeautifulSoup

base_url = 'https://quotes.toscrape.com'
authors = []

for page in range(1, 11):
    response = requests.get(f"{base_url}/page/{page}/")
    soup = BeautifulSoup(response.text, 'html.parser')
    quotes = soup.select('.quote')
    for quote in quotes:
        author = quote.select('.author')[0].text
        authors.append(author)
    # Проверка на последнюю страницу
    if not soup.select('.next'):
        break

author_counts = Counter(authors)
sorted_authors = sorted(author_counts.items(), key=lambda x: x[1], reverse=True)

for author, count in sorted_authors:
    print(f"{author}: {count} цитат")