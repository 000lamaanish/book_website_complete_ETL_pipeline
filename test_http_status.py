import requests
# from requests.adapters import HTTPAdapter
# from urllib3.util.retry import Retry

# retry_strategy = Retry(
#     total=3,
#     backoff_factor=1,
#     status_forcelist=[500, 502, 503, 504],
#     allowed_methods=["GET"]
# )

url = "https://books.toscrape.com/"

try:

    response = requests.get(url, timeout=10)

    response.raise_for_status()

    print("Request successful!")
    print("Status Code:", response.status_code)

except requests.exceptions.Timeout:

    print("The request timed out!")

except requests.exceptions.RequestException as e:

    print("Request failed:", e)