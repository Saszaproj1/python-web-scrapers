import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
all_books = []

domain = "https://books." + "toscrape.com"

for page in range(1, 5):
    url = domain + f"/catalogue/page-{page}.html"

    try:
        response = requests.get(url, headers=headers, timeout=10)

        if response.status_code == 200:
            response.encoding = "utf-8"
            soup = BeautifulSoup(response.text, "html.parser")
            cards = soup.find_all("article", class_="product_pod")

            for card in cards:
                a_tag = card.find("h3").find("a")
                title = a_tag.get("title") if a_tag else "Без названия"

                price_tag = card.find("p", class_="price_color")
                price = price_tag.get_text(strip=True) if price_tag else "Нет цены"

                href = a_tag.get("href") if a_tag else ""
                link = domain + "/catalogue/" + href

                all_books.append({
                    "title": title,
                    "price": price,
                    "link": link
                })

            print(f"Страница {page} успешно обработана")
    except Exception as e:
        print(f"Ошибка на странице {page}: {e}")

    time.sleep(1)

df = pd.DataFrame(all_books)
df.to_excel("books_sample.xlsx", index=False)
print(f"Готово! Собрано записей: {len(all_books)}")