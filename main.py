from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import json


def scrape_all_pages(driver):
    """Scrape quotes and authors from all pages"""
    all_quotes = []

    # Open the website
    driver.get("https://quotes.toscrape.com")

    while True:
        # Wait until quotes are loaded on the page
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "quote"))
        )

        # Get all quote elements
        quotes = driver.find_elements(By.CLASS_NAME, "quote")

        # Extract quote text and author
        for q in quotes:
            all_quotes.append({
                "quote": q.find_element(By.CLASS_NAME, "text").text,
                "author": q.find_element(By.CLASS_NAME, "author").text
            })

        # Try to go to the next page
        try:
            driver.find_element(By.CSS_SELECTOR, "li.next a").click()
        except:

            break

    return all_quotes


def main():

    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    # Start Chrome using WebDriver Manager
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    data = scrape_all_pages(driver)
    driver.quit()

    # Save data to JSON file
    with open("quotes.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

    print(f"Scraped {len(data)} quotes and saved to quotes.json")


if __name__ == "__main__":
    main()