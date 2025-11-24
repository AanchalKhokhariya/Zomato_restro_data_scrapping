from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import json
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import os

with open("restaurant.json", "r") as f:
    restaurant_links = json.load(f)

FINAL_FILE = "Zomato_final_data.json"

try:
    with open("FINAL_FILE.json", "r", encoding="utf-8") as f:
        final_data = json.load(f)
except:
    final_data = {}

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

print(f"\nTotal restaurants available: {len(restaurant_links)}")
print(f"Already scraped: {len(final_data)}\n")

for index, entry in enumerate(restaurant_links):

    key = f"restaurant_{index+1}"

    if key in final_data:
        print(f"{key} already scraped. Skipping.")
        continue

    url = entry["restaurant_url"]
    if not url:
        continue

    print(f"\nOpening Restaurant {index+1}: {url}")
    driver.get(url)
    time.sleep(4)

    try: name = driver.find_element(By.TAG_NAME, "h1").text
    except: name = "N/A"

    try: address = driver.find_element(By.CLASS_NAME, "ckqoPM").text
    except: address = "N/A"

    try: opens = driver.find_element(By.CLASS_NAME, "dfwCXs").text
    except: opens = "N/A"

    try: price = driver.find_element(By.CLASS_NAME, "ePRRqr").text
    except: price = "N/A"

    try: delivery_rating = driver.find_element(By.CLASS_NAME, "jcWdhP").text
    except: delivery_rating = "N/A"

    try:
        dining_rating = driver.find_element(By.XPATH,"//div[contains(text(),'Dining Ratings')]/preceding::div[contains(@class,'cILgox')][1]").text
    except:
        dining_rating = "N/A"

    try:
        driver.execute_script("window.scrollBy(0, 700);")
        time.sleep(1)
        menu_img_el = wait.until(EC.presence_of_element_located(
            (By.XPATH, "//img[contains(@src,'data/menus')]")
        ))
        menu_img = menu_img_el.get_attribute("src")
    except:
        menu_img = "Not Found"

    try:
        order_tab = driver.find_element(By.XPATH, "//a[contains(text(),'Order Online')]")
        driver.execute_script("arguments[0].scrollIntoView(true);", order_tab)
        time.sleep(1)
        order_tab.click()
        print("Order Online clicked!")
    except:
        print("Order Online tab not found")

    driver.execute_script("window.scrollBy(0, 1000);")
    time.sleep(2)

    try:
        meal_cards = wait.until(EC.presence_of_all_elements_located(
            (By.XPATH, "//div[contains(@class,'sc-iLWYPX')]")
        ))
    except:
        meal_cards = []

    print("Total menu items found:", len(meal_cards))

    meals = []
    for card in meal_cards:
        try:
            item_name = card.find_element(By.XPATH, ".//h4").text
        except:
            item_name = "N/A"

        try:
            item_price = card.find_element(By.XPATH, ".//span[contains(text(),'₹')]").text
        except:
            item_price = "N/A"

        meals.append({
            "Meal Name": item_name,
            "Price": item_price
        })

    final_data[key] = {
        "URL": url,
        "Name": name,
        "Address": address,
        "Opens At": opens,
        "Price": price,
        "Dining Rating": dining_rating,
        "Delivery Rating": delivery_rating,
        "Menu Image URL": menu_img,
        "Meals": meals
    }

    # Write incrementally (safe on crashes)
    with open("FINAL_FILE.json", "w", encoding="utf-8") as f:
        json.dump(final_data, f, indent=4, ensure_ascii=False)

    print(f"{key} saved successfully!")

print("\n Scraping complete. Results saved to Zomato_final_data.json.")
driver.quit()