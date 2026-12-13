# 🕷️ Python Web Scrapers Portfolio

Набор готовых парсеров для автоматического сбора данных с веб-сайтов и выгрузки структурированных отчетов в **Excel (`.xlsx`)** и **CSV**.

## 🛠 Стек технологий
* **Python 3**
* **Requests** — работа с HTTP-запросами, заголовками и параметрами
* **BeautifulSoup4** — разбор HTML-структуры и извлечение атрибутов
* **Pandas / OpenPyXL** — очистка данных и экспорт в готовые таблицы

## 📂 Проекты в репозитории

### 1. Парсер каталога книжного магазина (`books_parser/`)
Скрипт автоматически проходит по страницам каталога, собирает карточки товаров и формирует итоговую таблицу.
* **Что собирает:** полное название товара, актуальную цену (с исправлением кодировки), прямую ссылку на карточку.
* **Особенности реализации:**
  * Автоматическая пагинация по страницам каталога
  * Защита от сбоев сети (`timeout`, `try/except`) и отсутствующих тегов (`None`-проверки)
  * Вежливые задержки между запросами (`time.sleep`) для защиты от блокировок
* **Пример результата:** см. файл `books_parser/books_sample.xlsx`

### 2. Парсер базы цитат (`quotes_parser/`)
Сбор текстовых данных и мета-тегов со всех страниц сайта с объединением списков в удобный для Excel формат.
* **Что собирает:** текст цитаты, автора, список тегов.
* **Пример результата:** см. файл `quotes_parser/quotes_sample.xlsx`

## 🚀 Как запустить локально

1. Клонируйте репозиторий:
   ```bash
   git clone https://github.com
   ```
2. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```
3. Запустите нужный скрипт:
   ```bash
   python books_parser/parser.py
   ```





---

# 🕷️ Python Web Scrapers Portfolio (EN)

A collection of ready-to-use Python web scrapers for automated data extraction and exporting structured reports to **Excel (`.xlsx`)** and **CSV**.

## 🛠 Tech Stack
* **Python 3**
* **Requests** — HTTP requests, custom headers, and session handling
* **BeautifulSoup4** — HTML parsing and data extraction
* **Pandas / OpenPyXL** — data cleaning and Excel report generation

## 📂 Projects

### 1. Bookstore Catalog Scraper (`books_parser/`)
Automatically navigates through catalog pages, collects product cards, and generates a clean spreadsheet.
* **Extracted data:** full book title, current price, direct product link.
* **Sample output:** `books_parser/books_sample.xlsx`

### 2. Quotes Database Scraper (`quotes_parser/`)
Extracts text data and authors across multiple pages into a structured Excel table.
* **Extracted data:** quote text, author name.
* **Sample output:** `quotes_parser/quotes_sample.xlsx`

## 🚀 Quick Start
1. Install dependencies: `pip install -r requirements.txt`
2. Run a scraper: `python books_parser/parser.py`
