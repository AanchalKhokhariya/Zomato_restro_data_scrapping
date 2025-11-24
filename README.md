# Zomato Scraping Project

This project automates the extraction of restaurant information and menu details from Zomato using Selenium. It includes two main scripts: one for collecting restaurant links and another for scraping detailed data from each restaurant page.

---

## 1. scrap_links.py

This script:

- Opens Zomato → Rajkot
- Searches for "Pure Veg"
- Applies the Pure Veg filter
- Scrolls until all restaurant cards are loaded
- Collects each restaurant's URL
- Saves the collected URLs into `restaurant.json`

---

## 2. scrap_data.py

This script:

- Reads URLs from `restaurant.json`
- Opens each restaurant page
- Scrapes the following:
  - Restaurant Name  
  - Address  
  - Opening Time  
  - Average Price  
  - Dining Rating  
  - Delivery Rating  
  - Menu Image URL  
  - List of Menu Items (name + price)
- Saves data incrementally into `FINAL_FILE.json`
- Skips restaurants that were already scraped to avoid duplicates

---

## Output Files

- **restaurant.json** – Contains all collected restaurant URLs  
- **FINAL_FILE.json** – Contains detailed scraped data (updated continuously)  
- **Zomato_final_data.json** – Final combined data after scraping completes

---

## How the Project Works (Short Summary)

1. Run `scrap_links.py` → collects all restaurant links.  
2. Run `scrap_data.py` → scrapes full restaurant details.  
3. Data is stored safely and updated even if the script stops midway.

---

## Purpose

This project helps automate the collection of restaurant data and menu information from Zomato for analysis, datasets, or research use.
