from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import json
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

driver.get("https://www.zomato.com/india")
time.sleep(4)

driver.find_element(By.CSS_SELECTOR, 'a[href="https://www.zomato.com/rajkot"]').click()
time.sleep(3)

search_box = driver.find_element(By.XPATH, "//input[@placeholder='Search for restaurant, cuisine or a dish']")
search_box.click()
time.sleep(1)
search_box.send_keys("Pure Veg")
time.sleep(1)
search_box.send_keys(Keys.ENTER)
time.sleep(3)

pureveg = driver.find_elements(By.XPATH, "//p[normalize-space(text())='Pure veg']")
if pureveg:
    pureveg[0].click()
time.sleep(3)


def get_links():
    return driver.find_elements(By.CLASS_NAME, "kCiEKB")


print("Scrolling and loading cards...")

previous_count = 0

while True:
    driver.execute_script("window.scrollBy(0, 1500);")
    time.sleep(10)

    links = get_links()
    current_count = len(links)

    print(f"Found links: {current_count}")

    if current_count == previous_count:
        print("\nNo new links detected. Stopping scrolling...")
        break

    previous_count = current_count


print("\nTotal restaurant links collected:", len(links))

restaurant_data = []

for idx, ele in enumerate(links, start=1):
    url = ele.get_attribute("href")
    restaurant_data.append({
        "id": idx,
        "restaurant_url": url
    })
    print(restaurant_data)

with open("scraped_restro_links.json", "w", encoding="utf-8") as f:
    json.dump(restaurant_data, f, indent=4, ensure_ascii=False)

print("\nSaved JSON to restaurants.json")

driver.quit()
