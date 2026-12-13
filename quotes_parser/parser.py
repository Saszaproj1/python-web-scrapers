import requests
from bs4 import BeautifulSoup
import pandas as pd

all_quotes = []
domain = "https://quotes." + "toscrape.com"

for page in range(1, 6):
    response = requests.get(domain + f"/page/{page}/")
    soup = BeautifulSoup(response.text, "html.parser")

    for q in soup.find_all("div", class_="quote"):
        all_quotes.append({
            "quote": q.find("span", class_="text").text,
            "author": q.find("small", class_="author").text
        })

    print(f"Страница {page} готова")

pd.DataFrame(all_quotes).to_excel("quotes_sample.xlsx", index=False)
print(f"Готово! Собрано цитат: {len(all_quotes)}")
