
import requests
import logging

from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from bs4 import BeautifulSoup
from urllib.parse import urljoin

import csv
import json
import os

RAW_DATA_DIR = os.path.join("data", "raw")

os.makedirs(RAW_DATA_DIR, exist_ok=True)

# Configure logging
logging.basicConfig(level=logging.INFO)


# Configure retry strategy
retry_strategy = Retry(
    total=3,
    backoff_factor=1,
    status_forcelist=[500, 502, 503, 504],
    allowed_methods=["GET"]
)


# Create reusable session
session = requests.Session()

session.headers.update({
    "User-Agent": "Mozilla/5.0 (compatible; BookScraper/1.0)"
})

adapter = HTTPAdapter(max_retries=retry_strategy)

session.mount("https://", adapter)

# Reusable page-fetching function
def fetch_page(url):

    try:
        response = session.get(url, timeout=10)
        response.raise_for_status()

        logging.info("Successfully fetched: %s", url)

        return response.text

    except requests.exceptions.RequestException as e:

        logging.error("Request failed for %s: %s", url, e)

        return None


# Main scraping process
base_url = "https://books.toscrape.com/"

current_url=base_url

book_records = []

while current_url:

    logging.info("Scraping URL: %s", current_url)

    html = fetch_page(current_url)

    if html is None:
        break

    soup = BeautifulSoup(html, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:
        
    # Extract title safely
        title_element = book.find("h3")

        if title_element and title_element.find("a"):
            title = title_element.find("a").get("title")
        else:
            title = None

    # Extract price safely
        price_element = book.find("p", class_="price_color")

        if price_element:
            price = price_element.get_text(strip=True).replace("Â", "")
        else:
            price = None

    # Extract rating safely
        rating_element = book.find("p", class_="star-rating")

        if rating_element and len(rating_element.get("class", [])) > 1:
            rating = rating_element.get("class")[1]
        else:
            rating = None

    # Extract availability safely
        availability_element = book.find("p", class_="availability")

        if availability_element:
            availability = availability_element.get_text(strip=True)
        else:
            availability = None

    # Extract product URL safely
        if title_element and title_element.find("a"):
            relative_url = title_element.find("a").get("href")

            if relative_url:
                product_url = urljoin(current_url, relative_url)
            else:
                product_url = None
        else:
            product_url = None

    # Create dictionary
        book_data = {
            "title": title,
            "price": price,
            "rating": rating,
            "availability": availability,
            "product_url": product_url
        }

        book_records.append(book_data)


    logging.info(
        "Books collected so far: %s",
        len(book_records)
    )

    next_button = soup.find("li", class_="next")

    if next_button:
        next_page = next_button.find("a").get("href")
        current_url = urljoin(current_url, next_page)

    else:
        current_url = None


print("\nScraping completed!")
print("Total books extracted:", len(book_records))
print("First book:", book_records[0] if book_records else None)
print("Last book:", book_records[-1] if book_records else None)


csv_file = os.path.join(RAW_DATA_DIR, "books_raw.csv")

with open(csv_file, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "title",
            "price",
            "rating",
            "availability",
            "product_url"
        ]
    )

    writer.writeheader()
    writer.writerows(book_records)

logging.info("Raw CSV file created: %s", csv_file)

json_file = os.path.join(RAW_DATA_DIR, "books_raw.json")

with open(json_file, "w", encoding="utf-8") as file:

    json.dump(
        book_records,
        file,
        indent=4,
        ensure_ascii=False
    )

logging.info("Raw JSON file created: %s", json_file)