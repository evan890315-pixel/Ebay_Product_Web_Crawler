🛒 eBay Gaming Laptop Scraper Project
📋 Project Overview

This is a Python + Selenium project designed to scrape eBay for gaming laptops with dedicated graphics cards. It allows filtering by price range and exports the collected data to an Excel file.

🎯 Features

✅ Automated search for gaming laptops on eBay
✅ Price range filtering (e.g., $400–$900, customizable)
✅ Filter for laptops with dedicated graphics cards
✅ Scrape detailed product information:

Product Title

Price

Condition (Used / Refurbished)

Shipping Cost

Seller Location

Product Link

✅ Automatic export to Excel
✅ Basic statistics (lowest, highest, average price)
✅ Headless mode (runs in the background without opening a browser)

🛠️ Tech Stack

Python 3.8+

Selenium 4.16 – Web automation

Pandas 2.1 – Data processing

OpenPyXL 3.1 – Excel read/write

WebDriver Manager 4.0 – Automatic ChromeDriver management

📦 Installation

Install Python packages:

pip install -r requirements.txt


Make sure Google Chrome is installed
The script will automatically download the matching ChromeDriver, but Google Chrome must be installed on your computer.

Run the script:

# Full version (requires Chrome)
python ebay_laptop_scraper.py

# Demo version (simulated data, no Chrome required)
python ebay_laptop_scraper_demo.py

⚙️ Custom Settings
Modify price range

In main() of ebay_laptop_scraper.py:

MIN_PRICE = 400  # Minimum price in USD
MAX_PRICE = 900  # Maximum price in USD
MAX_ITEMS = 15   # Number of products to scrape

Modify search keyword

In EbayLaptopScraper.build_search_url():

keyword = "gaming+laptop+dedicated+graphics"  # Customize your search keywords

📊 Sample Output
Terminal Output
================================================================================
eBay Gaming Laptop Scraper
Search condition: Laptops with dedicated graphics
================================================================================
Launching Chrome browser...
Accessing eBay...
Search condition: Price $400 - $900

Scraping product data...

Found 60 items
✓ [1] Dell Gaming Laptop - Intel i7, NVIDIA RTX 3060... - $599.99
✓ [2] HP Pavilion Gaming - AMD Ryzen 5, GTX 1650... - $649.00
...
✓ [15] ASUS ROG Strix - Intel i9, RTX 3070... - $899.00

Successfully scraped 15 items!

Data preview (first 5 entries):
================================================================================
[1] Dell Gaming Laptop - Intel i7, NVIDIA RTX 3060, 16GB RAM
    💰 Price: $599.99
    📦 Condition: Used - Very Good
    🚚 Shipping: Free shipping
    📍 Location: From United States

...

✓ Data saved to: ebay_gaming_laptops_400_900.xlsx
  Total 15 entries

Price statistics:
  Lowest: $412.50
  Highest: $899.00
  Average: $678.32
  Median: $665.00

================================================================================
✓ Scraping complete!

Excel Output

The Excel file contains the following columns:

title: Product title

price: Price (USD)

condition: Product condition

shipping: Shipping information

location: Seller location

link: Product link (clickable)

scraped_at: Timestamp of scraping

🎓 Key Points for Interviews

Selenium Core Skills

# Wait for element to load
self.wait.until(
    EC.presence_of_element_located((By.CLASS_NAME, "s-item"))
)

# Find all products
items = self.driver.find_elements(By.CLASS_NAME, "s-item")

# Extract product info
title = item.find_element(By.CLASS_NAME, "s-item__title").text
price = item.find_element(By.CLASS_NAME, "s-item__price").text


Error Handling

try:
    laptop_info = self.extract_item_info(item)
    if laptop_info:
        self.laptops_data.append(laptop_info)
except Exception as e:
    print(f"Skipped an item: {str(e)}")
    continue


Data Processing & Export

# Create DataFrame
df = pd.DataFrame(self.laptops_data)

# Save to Excel
df.to_excel(output_path, index=False, sheet_name='Gaming Laptops')


Object-Oriented Design

Encapsulated scraping logic in a class

Clear method responsibilities

Easy to maintain and extend

🚀 Future Improvements

Add multi-page scraping

Support more filters (RAM, CPU, screen size)

Add price tracking (monitor price changes over time)

Support other e-commerce platforms (Amazon, Newegg)

Visualize data (price distribution charts)

Build a web-based UI

Add notifications (email alerts for price drops)

⚠️ Notes

Legal use: Follow eBay’s Terms of Service, avoid excessive scraping

Network: Requires a stable internet connection

Dynamic pages: eBay may update their page structure, update selectors accordingly

Execution time: Each item takes ~0.5–1 second; scraping 15 items ~10–20 seconds

📞 Contact

Author: Evan Chen (Ya-Che Wu)
Email: evan890315@gmail.com

GitHub: github.com/evan890315-pixel

📄 License

MIT License

💼 Project Value (For Interviews)

This project demonstrates the following skills:

Technical Skills

✅ Selenium automation framework
✅ Web element location (By.CLASS_NAME, By.ID)
✅ Wait mechanisms (WebDriverWait, Expected Conditions)
✅ Error handling & exception capture
✅ Data processing (Pandas)
✅ Excel read/write (OpenPyXL)

Software Engineering Practice

✅ Object-oriented design
✅ Clear code structure
✅ Well-documented & commented
✅ High configurability
✅ Easy to maintain

Problem Solving

✅ Handling dynamic webpages
✅ Data cleaning & validation
✅ Performance optimization (headless mode)
✅ User-friendly output

Though this project may seem simple, it covers most of the Selenium skills expected from a QA engineer or automation developer.
