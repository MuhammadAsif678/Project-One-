import requests
from bs4 import BeautifulSoup
import pandas as pd 

data = []

for page in range(1,4):
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")
    books = soup.select(".product_pod")

    for book in books:
        title = book.h3.a["title"]
        price = book.select_one(".price_color").text
        rating = book.p["class"][1]
        data.append([title, price, rating])
       
df = pd.DataFrame(data , columns = ["Title", "Price", "Rating"])

df.to_excel("data.xlsx", index = False)

print ("Data saved successfully")




