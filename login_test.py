from selenium import webdriver
from selenium.webdriver.common.by import By 
import time 

driver = webdriver.Chrome() 
driver.get("http://localhost:8081/rms/admin.php") 

username_field = driver.find_element(By.NAME, "username")
username_field.send_keys("admin") 

password_field = driver.find_element(By.NAME, "password")
password_field.send_keys("admin") 

login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
login_button.click()

time.sleep(5)

expected_url = "http://localhost:8081/rms/adashboard.php" 
actual_url = driver.current_url

assert actual_url == expected_url, f"Login Failed! Expected URL: {expected_url}, but got: {actual_url}"

print("Login Test Passed! User successfully reached the dashboard.")
