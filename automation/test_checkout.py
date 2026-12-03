from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    wait.until(EC.url_to_be(
        "https://www.saucedemo.com/inventory.html"
    ))
    wait.until(
        EC.element_to_be_clickable(
            (By.ID, "add-to-cart-sauce-labs-backpack")
        )
    ).click()
    cart_badge = wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "shopping_cart_badge")
        )
    )
    assert cart_badge.text == "1"

    wait.until(
        EC.element_to_be_clickable(
            (By.CLASS_NAME, "shopping_cart_link")
        )
    ).click()
    wait.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "cart_item")
        )
    )
    assert "Sauce Labs Backpack" in driver.page_source
    wait.until(
        EC.element_to_be_clickable(
            (By.ID, "checkout")
        )
    ).click()
    wait.until(
        EC.visibility_of_element_located(
            (By.ID, "first-name")
        )
    ).send_keys("Test")
    wait.until(
        EC.visibility_of_element_located(
            (By.ID, "last-name")
        )
    ).send_keys("User")
    wait.until(
        EC.visibility_of_element_located(
            (By.ID, "postal-code")
        )
    ).send_keys("123456")
    wait.until(
        EC.element_to_be_clickable(
            (By.ID, "continue")
        )
    ).click()
    wait.until(EC.url_contains("checkout-step-two.html"))
    wait.until(
        EC.element_to_be_clickable(
            (By.ID, "finish")
        )
    ).click()

    wait.until(EC.url_to_be(
        "https://www.saucedemo.com/checkout-complete.html"
    ))
    confirmation = wait.until(
        EC.visibility_of_element_located(
            (By.ID, "checkout_complete_container")
        )
    )
    assert confirmation.is_displayed()

    print("Checkout successful!")
    print("TEST PASSED")

except Exception as e:
    print("TEST FAILED:", e)
    raise

finally:
    driver.quit()