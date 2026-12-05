import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

# Find all books
books = soup.find_all(
    "article",
    class_="product_pod"
)

print("total books length", len(books))

for book in books:
    title= soup.find("h3").find("a").get("title")
    price=book.find("p",class_="price_color").get_text(strip=True)

    print("Title:",title)
    print("Price",price)
    print("-" * 40)