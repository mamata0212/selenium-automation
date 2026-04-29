from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_w3schools_navigation():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    wait = WebDriverWait(driver, 10)

    # Open W3Schools directly
    driver.get("https://www.w3schools.com/")
    driver.maximize_window()

    # Click HTML from homepage menu/dashboard
    html_link = wait.until(
        EC.element_to_be_clickable((By.LINK_TEXT, "HTML"))
    )
    html_link.click()

    # Verify HTML page loaded
    wait.until(EC.title_contains("HTML"))

    print("\n===== TEST SUMMARY =====")
    print("Step 1: Opened W3Schools homepage → PASS")
    print("Step 2: Clicked HTML link → PASS")
    print("Step 3: Verified HTML page loaded → PASS")
    print("Final Result: TEST PASSED")

    driver.quit()