"""
CodeAlpha Data Analytics Internship - Task 1: Web Scraping
Scrapes book data (title, price, rating, availability, category, link)
from books.toscrape.com, a site built for scraping practice.
"""
import time
import re
import requests
import pandas as pd
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://books.toscrape.com/"
HEADERS = {"User-Agent": "Mozilla/5.0 (CodeAlpha internship learning project)"}
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
DELAY = 1  # seconds between requests, be polite to the server


def get_soup(url):
    resp = requests.get(url, headers=HEADERS, timeout=15)
    resp.raise_for_status()
    resp.encoding = "utf-8"
    return BeautifulSoup(resp.text, "html.parser")


def get_categories():
    """Return {category_name: category_url} from the sidebar."""
    soup = get_soup(BASE_URL)
    links = soup.select("div.side_categories ul li ul li a")
    return {a.get_text(strip=True): urljoin(BASE_URL, a["href"]) for a in links}


def parse_books(soup, page_url, category):
    rows = []
    for book in soup.select("article.product_pod"):
        title = book.h3.a["title"]
        link = urljoin(page_url, book.h3.a["href"])
        price = float(re.sub(r"[^\d.]", "", book.select_one("p.price_color").text))
        rating_word = book.select_one("p.star-rating")["class"][1]
        in_stock = "In stock" in book.select_one("p.availability").text
        rows.append({
            "title": title,
            "category": category,
            "price_gbp": price,
            "rating": RATING_MAP.get(rating_word),
            "in_stock": in_stock,
            "url": link,
        })
    return rows


def scrape_category(name, url):
    all_rows, page_url = [], url
    while page_url:
        soup = get_soup(page_url)
        all_rows.extend(parse_books(soup, page_url, name))
        nxt = soup.select_one("li.next a")
        page_url = urljoin(page_url, nxt["href"]) if nxt else None
        time.sleep(DELAY)
    return all_rows


def main(max_categories=None):
    categories = get_categories()
    if max_categories:
        categories = dict(list(categories.items())[:max_categories])

    data = []
    for i, (name, url) in enumerate(categories.items(), 1):
        print(f"[{i}/{len(categories)}] Scraping: {name}")
        try:
            data.extend(scrape_category(name, url))
        except requests.RequestException as e:
            print(f"  Failed {name}: {e}")

    df = pd.DataFrame(data).drop_duplicates(subset="url")
    df.to_csv("books_dataset.csv", index=False, encoding="utf-8-sig")
    print(f"\nSaved {len(df)} books to books_dataset.csv")
    print(df.head())
    print(df.describe(include="all").T[["count"]])


if __name__ == "__main__":
    main()  # use main(max_categories=3) for a quick test run
