import requests
from bs4 import BeautifulSoup

target_price = float(input("Введите цену товара: "))

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}

base_url = 'https://scrapingclub.com/exercise/list_basic/'
next_page_url = base_url
all_products = []

while next_page_url:
    response = requests.get(next_page_url, headers=headers)
    soup = BeautifulSoup(response.content, "html.parser")
    
    product_cards = []
    for div in soup.find_all("div", recursive=False):
        if div.find("h4") and div.find("h5"):
            product_cards.append(div)
    
    if not product_cards:
        break
    
    for card in product_cards:
        name_tag = card.find('h4')
        name = name_tag.text.strip() if name_tag else 'Без названия'
        
        price_tag = card.find('h5')
        price_str = price_tag.text.strip() if price_tag else '0$'
        
        try:
            price_num = float(price_str.replace('$', ''))
        except:
            price_num = 0
        
        all_products.append({'name': name, 'price': price_num})
    
    next_tag = soup.find('a', string='Next')
    if next_tag and next_tag.get('href'):
        next_page_url = 'https://scrapingclub.com' + next_tag['href']
    else:
        next_page_url = None
    
    print(f"Страница обработана, найдено товаров: {len(product_cards)}")

if all_products:
    closest_product = min(all_products, key=lambda x: abs(x['price'] - target_price))
    print(f"\nБлижайший по цене товар:")
    print(f"Название: {closest_product['name']}")
    print(f"Цена: ${closest_product['price']:.2f}")
else:
    print("Не удалось найти ни одного товара.")