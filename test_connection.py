import requests

# website url
url = "https://books.toscrape.com/"

# send http get request to website
response=requests.get(url)

# display response information
print("Status Code:", response.status_code)
print("Website Url:", response.url)
print("Contetnt type:", response.headers.get("Content-type"))
print("HTML Content:")
print(response.text[:1000])
