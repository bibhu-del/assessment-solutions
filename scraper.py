import requests
from bs4 import BeautifulSoup
import pandas as pd

search = input("Enter product to search: ")

url = f"https://mdcomputers.in/index.php?route=product/search&search={search}"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, "html.parser")

products = []

cards = soup.select(".product-layout")

for card in cards:
    name = card.select_one("h4")
    price = card.select_one(".price")
    link = card.select_one("a")

    products.append({
        "Product": name.text.strip() if name else "N/A",
        "Price": price.text.strip() if price else "N/A",
        "Link": link["href"] if link else "N/A"
    })

df = pd.DataFrame(products)

print(df)

df.to_csv("products.csv", index=False)

print("Saved to products.csv")