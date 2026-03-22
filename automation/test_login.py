from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Open browser
driver = webdriver.Chrome()

# Open website
driver.get("https://www.saucedemo.com/")

# Enter username
driver.find_element(By.ID, "user-name").send_keys("standard_user")

# Enter password
driver.find_element(By.ID, "password").send_keys("secret_sauce")

# Click login
driver.find_element(By.ID, "login-button").click()

# Wait 3 seconds
time.sleep(3)

# Check result
if "inventory" in driver.current_url:
    print("Test Passed")
else:
    print("Test Failed")

# Close browser
driver.quit()