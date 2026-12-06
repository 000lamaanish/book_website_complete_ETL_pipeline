import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# 1. Configure retry strategy
retry_strategy = Retry(
    total=3,
    backoff_factor=1,
    status_forcelist=[500, 502, 503, 504],
    allowed_methods=["GET"]
)

# 2. Create reusable session
session = requests.Session()

# 3. Attach retry configuration
adapter = HTTPAdapter(max_retries=retry_strategy)
session.mount("https://", adapter)


# 4. Create reusable function
def fetch_page(url):

    try:
        response = session.get(url, timeout=10)

        response.raise_for_status()

        print(f"Successfully fetched: {url}")

        return response.text

    except requests.exceptions.RequestException as e:

        print(f"Request failed: {e}")

        return None


# 5. Test the function
url = "https://books.toscrape.com/"

html = fetch_page(url)

if html is not None:
    print("HTML content received successfully!")
    print(html[:500])