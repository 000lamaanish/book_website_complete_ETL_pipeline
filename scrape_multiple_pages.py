import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import csv
import json

base_url = "https://books.toscrape.com/"

book_records = []

# Scrape pages 1 to 5
for page_number in range(1, 51):
    if page_number == 1:
        page_url = base_url
    else:
        page_url = urljoin(
            base_url,
            f"catalogue/page-{page_number}.html"
        )

    print(f"Scraping page {page_number}: {page_url}")

    response = requests.get(page_url)

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all(
        "article",
        class_="product_pod"
    )

    for book in books:

        title = book.find("h3").find("a").get("title")

        price = book.find(
            "p",
            class_="price_color"
        ).get_text(strip=True).replace("Â", "")

        rating_element = book.find("p", class_="star-rating")
        rating = rating_element.get("class")[1]

        availability = book.find(
            "p",
            class_="availability"
        ).get_text(strip=True)

        relative_url = book.find("h3").find("a").get("href")
        product_url = urljoin(page_url, relative_url)

        book_data = {
            "title": title,
            "price": price,
            "rating": rating,
            "availability": availability,
            "product_url": product_url
        }

        book_records.append(book_data)

    print(f"Books collected so far: {len(book_records)}")

print("\nScraping completed!")
print("Total books extracted:", len(book_records))

print("\nFirst book:")
print(book_records[0])

print("\nLast book:")
print(book_records[-1])

# Export records to CSV
with open("books_raw.csv", "w", newline="", encoding="utf-8") as file:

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

    # converting into csv
    writer.writerows(book_records)

print("CSV file created successfully!")

# Export records to JSON
with open("books_raw.json", "w", encoding="utf-8") as file:

    json.dump(
        book_records,
        file,
        indent=4,
        ensure_ascii=False
    )

print("JSON file created successfully!")