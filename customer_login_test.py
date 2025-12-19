from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("http://localhost:8081/rms/index.php")

username_field = driver.find_element(By.NAME, "email")
username_field.send_keys("syedarukaiya989@gmail.com")

password_field = driver.find_element(By.NAME, "password")
password_field.send_keys("asdf1234")

login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
login_button.click()

time.sleep(5)

expected_url = "http://localhost:8081/rms/cdashboard.php"
actual_url = driver.current_url

assert actual_url == expected_url, f"Login failed! Expected URL: {expected_url}, but got: {actual_url}"

print("Login test passed.")

