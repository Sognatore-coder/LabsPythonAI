import random, requests
from bs4 import BeautifulSoup

all_quotes = []
for page in range(1, 11):
    soup = BeautifulSoup(requests.get(f'https://quotes.toscrape.com/page/{page}/').text, 'html.parser')
    for quote in soup.select('.quote'):
        all_quotes.append(quote.select('.text')[0].text)

random_quotes = random.sample(all_quotes, min(5, len(all_quotes)))
for i, q in enumerate(random_quotes, 1):
    print(f"{i}. {q}")