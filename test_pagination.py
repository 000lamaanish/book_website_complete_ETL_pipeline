base_url = "https://books.toscrape.com/catalogue/"

for page_number in range(2, 6):

    page_url = base_url + f"page-{page_number}.html"

    print(page_url)