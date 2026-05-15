import requests
from bs4 import BeautifulSoup

url = 'http://olympus.realpython.org/profiles'
page = requests.get(url)
soup = BeautifulSoup(page.content, 'html.parser')

for link in soup.find_all('a'):
    href = link.get('href')
    if href:
        print(f"http://olympus.realpython.org{href}")