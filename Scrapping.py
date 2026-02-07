import requests
from bs4 import BeautifulSoup
import pandas as pd 

data = []

for page in range(1,4):
    url = f"https://books.toscrape.com/catalogue/page-{page}.html"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")
    books = soup.find_all('article', class_="product_pod")

    for book in books:
        title = book.find('h3').find('a')["title"]
        rating_tag = book.find("p", class_="star-rating")
        rating = rating_tag["class"][1]
        price = book.find('p', class_= 'price_color').text
        data.append([title, price, rating])
       
df = pd.DataFrame(data , columns = ["Title", "Price", "Rating"])

df.to_excel("books.xlsx", index = False)

print ("Data saved successfully")
