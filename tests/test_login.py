from selenium import webdriver
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_valid_login():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    wait = WebDriverWait(driver, 10)

    # Open login page
    driver.get("https://the-internet.herokuapp.com/login")

    # Enter valid credentials
    driver.find_element(By.ID, "username").send_keys("tomsmith")
    driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")

    # Click login button
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    # Wait for success message
    success_message = wait.until(
        EC.presence_of_element_located((By.ID, "flash"))
    ).text

    # Validate login success
    assert "You logged into a secure area!" in success_message

    print("\n===== TEST SUMMARY =====")
    print("Valid login tested → PASS")
    print("Login successful → PASS")
    print("Success message verified → PASS")

    driver.quit()