from bs4 import BeautifulSoup
import sys
sys.stdout.reconfigure(encoding='utf-8')
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time
import os
n = 390
# Setup Chrome driver
service = Service(r"C:\Users\User\Downloads\chromedriver-win64\chromedriver-win64\chromedriver.exe")
driver = webdriver.Chrome(service=service)
for i in range (n):

 base_url = "https://www.daraz.pk/catalog/?q=skin%[i]care&page=%7B%7D"
 file_path = "table.csv"

# Create CSV file with headers if it doesn't exist
if not os.path.exists(file_path):
    pd.DataFrame(columns=[
        "Product Name", "Price", "Total Sold", "Total Reviews",
        "Seller", "Seller Rating", "Ratings", "Color", "Discount", "Link"
    ]).to_csv(file_path, index=False, encoding="utf-8")
    print("Created new CSV file with headers")

for page in range(1, 73):
    url = base_url.format(page)
    print(f"\nScraping page {page} ...")
    
    try:
        driver.get(url)
        time.sleep(2)

        soup = BeautifulSoup(driver.page_source, "html.parser")
        cards = soup.find_all('div', class_='buTCk')

        product_count = 0
        for card in cards:
            product_count += 1
            print(f"Processing product {product_count} on page {page}")
            row = {}

            # Extract basic product info from listing page
            name = card.find('div', class_='RfADt')
            price = card.find('span', class_='ooOxS')
            rateC = card.find('span', class_='qzqFw')
            sold = card.find('span', class_='_1cEkb')
            link_tag = card.find("a", href=True)

            link = "https:" + link_tag["href"] if link_tag else "N/A"

            row["Product Name"] = name.text.strip() if name else "N/A"
            row["Price"] = price.text.strip() if price else "N/A"
            row["Total Reviews"] = rateC.text.strip() if rateC else "N/A"
            row["Total Sold"] = sold.text.strip() if sold else "N/A"
            row["Link"] = link

            # Extract detailed info from product page
            try:
                driver.get(link)
                WebDriverWait(driver, 10).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, ".pdp-mod-product-badge-title"))
                )
                driver.execute_script("window.scrollBy(0, 1000);")
                time.sleep(3)

                dsoup = BeautifulSoup(driver.page_source, "html.parser")

                # Extract detailed product information
                s = dsoup.select_one("a.seller-name_detail-name, div.seller-name_detail a")
                sp = dsoup.select_one("div.seller-info-value.rating-positive")
                d = dsoup.select_one("span.pdp-product-price__discount")
                r = dsoup.select_one("span.score-average")
                color_tag = dsoup.select_one("span.sku-name")

                row["Seller"] = s.text.strip() if s else "N/A"
                row["Seller Rating"] = sp.text.strip() if sp else "N/A"
                row["Ratings"] = r.text.strip() if r else "No Rating"
                row["Color"] = color_tag.text.strip() if color_tag else "N/A"
                row["Discount"] = d.text.strip() if d else "N/A"

                print(f"Success: {row['Product Name'][:30]}...")

            except Exception as e:
                print(f"Skipped product (error: {e})")
                # Fill with default values if extraction fails
                row["Seller"] = "N/A"
                row["Seller Rating"] = "N/A"
                row["Ratings"] = "N/A"
                row["Color"] = "N/A"
                row["Discount"] = "N/A"

            # Append this product to CSV immediately
            pd.DataFrame([row]).to_csv(file_path, mode="a", index=False, header=False, encoding="utf-8")
            
    except Exception as e:
        print(f"Error scraping page {page}: {e}")
        continue

driver.quit()
print(f"\nScraping complete! Data saved to {file_path}")