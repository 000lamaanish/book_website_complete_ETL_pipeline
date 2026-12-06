import requests

url = "https://books.toscrape.com/"

headers = {
    "User-Agent": "Mozilla/5.0 (compatible; BookScraper/1.0)"
}

response = requests.get(
    url,
    headers=headers,
    timeout=10
)

print("Status Code:", response.status_code)
print("User-Agent:", headers["User-Agent"])