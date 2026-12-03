from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome()
try:
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    wait = WebDriverWait(driver, 10)
    wait.until(EC.url_to_be(
        "https://www.saucedemo.com/inventory.html"
    ))

    print("Login successful!")
    print("TEST PASSED")

except Exception as e:
    print("TEST FAILED:", e)
    raise

finally:
    driver.quit()