from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("locked_out_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    error_message = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, '[data-test="error"]')
        )
    )

    expected_message = (
        "Epic sadface: Sorry, this user has been locked out."
    )
    assert error_message.text == expected_message
    expected_url = "https://www.saucedemo.com/"
    assert driver.current_url == expected_url
    
    print("Locked-out user correctly rejected!")
    print("TEST PASSED")

except Exception as e:
    print("TEST FAILED:", e)
    raise

finally:
    driver.quit()