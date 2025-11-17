import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import os
from dotenv import load_dotenv
import time

load_dotenv()

URL = os.getenv("URL")
SHEET_URL = os.getenv("SHEET_URL")
LINK_URL = os.getenv("LINK_URL")
CHROME_USER_AGENT = os.getenv("CHROME_USER_AGENT")

header = {
    "User-Agent": CHROME_USER_AGENT,
}

response = requests.get(URL, headers= header)

soup = BeautifulSoup(response.text, "html.parser")

price = soup.find_all(name="span", class_="PropertyCardWrapper__StyledPriceLine")
price_list = [prices.get_text().strip() for prices in price]

listing_link = soup.find_all(name="a", class_="property-card-link")
listing_link_list = [link.get('href').strip() for link in listing_link]

address = soup.select("address[data-test='property-card-addr']")
address_list = [addr.get_text().strip() for addr in address]

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get(SHEET_URL)
driver.maximize_window()

for i in range(len(price_list)): 
    google_inputs = driver.find_elements(By.CSS_SELECTOR, value="input.zHQkBf")
    submit_btn = driver.find_element(By.CSS_SELECTOR, value="span.snByac")
    time.sleep(2)
    google_inputs[0].send_keys(price_list[i])
    google_inputs[1].send_keys(listing_link_list[i])
    google_inputs[2].send_keys(address_list[i])
    submit_btn.click()
    time.sleep(3)
    driver.get(LINK_URL)