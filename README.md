# CodeAlpha_WebScraping

**CodeAlpha Data Analytics Internship, Task 1: Web Scraping**

Scrapes all books from [books.toscrape.com](https://books.toscrape.com/) (a practice site for scrapers) using `requests` + `BeautifulSoup`, handling category navigation and pagination, and saves a clean CSV dataset.

## Dataset columns
`title, category, price_gbp, rating (1-5), in_stock, url`

## Run
```
pip install -r requirements.txt
python scraper.py
```
Output: `books_dataset.csv` (~1000 books, 50 categories).

## Techniques used
- HTML parsing with CSS selectors
- Pagination ("next" button) and category navigation
- Data cleaning (price strings to floats, star-rating words to numbers)
- Polite scraping: User-Agent, delay between requests, error handling
