import requests
from bs4 import BeautifulSoup

# step1: website url
url="https://books.toscrape.com/"

# step2: send the http request
response=requests.get(url)

# step3: parse html
soup=BeautifulSoup(response.text, 'html.parser')

# step4:extract title
book=soup.find("article",class_="product_pod")

# step5: extract the tilt of the book
title=book.find("h3").find("a").get("title")

# step6: extract the price
price= book.find("p",class_="price_color").get_text(strip=True)

# step7: display the output
print("book title:", title)
print("Book price:",price)
