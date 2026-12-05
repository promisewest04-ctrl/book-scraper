import requests
from selectolax.lexbor import LexborHTMLParser
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

url = "https://sandbox.oxylabs.io/products"


options = Options()
options.add_argument("--headless")
driver = webdriver.Chrome(options=options)
driver.get(url)

WebDriverWait()


tree = LexborHTMLParser(html)
product_card = tree.css('.product-card')

all_products = []

for card in product_card:
    try:
        product_data = {
            "title": card.css_first(".title").text(strip=True),
            "price": card.css_first(".price-wrapper").text(strip=True)
        }
        all_products.append(product_data)
    except AttributeError:
        print("Skipping a product card with missing data.")
        continue

df = pd.DataFrame(all_products)
df.to_csv("products.csv")
