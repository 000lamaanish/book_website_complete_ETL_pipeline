import requests

from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# Configure retry strategy
retry_strategy = Retry(
    total=3,
    backoff_factor=1,
    status_forcelist=[500, 502, 503, 504],
    allowed_methods=["GET"]
)

# Create session
session = requests.Session()

# Create HTTP adapter
adapter = HTTPAdapter(max_retries=retry_strategy)

# Attach adapter to session
session.mount("https://", adapter)

url = "https://books.toscrape.com/"

try:

    response = session.get(url, timeout=10)

    response.raise_for_status()

    print("Request successful!")
    print("Status Code:", response.status_code)

except requests.exceptions.RequestException as e:

    print("Request failed:", e)