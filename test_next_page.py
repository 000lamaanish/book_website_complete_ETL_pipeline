import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://books.toscrape.com/"

response = requests.get(url, timeout=10)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

next_button = soup.find("li", class_="next")

if next_button:
    next_page = next_button.find("a").get("href")

    next_page_url = urljoin(url, next_page)

    print("Next page URL:", next_page_url)

else:
    print("No next page found!")