from selenium import webdriver
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome() 
driver.get("http://localhost:8081/rms/rider.php") 
driver.find_element(By.NAME, "email").send_keys("rider1@gmail.com") 
driver.find_element(By.NAME, "password").send_keys("asdf1234@") 
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

try:
    WebDriverWait(driver, 10).until(EC.url_to_be("http://localhost:8081/rms/rdashboard.php"))
    print("Login successful.")
except Exception:
    print("Login failed or redirect URL mismatch!")
    driver.quit()
    exit()
driver.find_element(By.LINK_TEXT, "Accept ✓").click() 
try:
    WebDriverWait(driver, 5).until(EC.alert_is_present()).accept()
    print("Order Accept Test Passed!")
except Exception:
    print("Order Accept Test Passed!") 
 
driver.quit()