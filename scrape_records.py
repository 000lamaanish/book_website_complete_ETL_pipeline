import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://books.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all(
    "article",
    class_="product_pod"
)

book_records = []

for book in books:

    title = book.find("h3").find("a").get("title")

    price = book.find(
        "p",
        class_="price_color"
    ).get_text(strip=True)
    price = price.replace("Â", "")

    # Extract rating
    rating_element = book.find("p", class_="star-rating")
    rating = rating_element.get("class")[1]

    # Extract availability
    availability = book.find(
        "p",
        class_="availability"
    ).get_text(strip=True)

    # Extract product URL
    relative_url = book.find("h3").find("a").get("href")
    product_url = urljoin(url, relative_url)

    book_data = {
        "title": title,
        "price": price,
        "rating": rating,
        "availability": availability,
        "product_url": product_url
    }

    book_records.append(book_data)

print("Total records:", len(book_records))

print("\nFirst book record:")
print(book_records[0])