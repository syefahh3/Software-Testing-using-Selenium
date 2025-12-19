from selenium import webdriver
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome() 
driver.get("http://localhost:8081/rms/index.php") 
driver.find_element(By.NAME, "email").send_keys("syedarukaiya989@gmail.com") 
driver.find_element(By.NAME, "password").send_keys("asdf1234@") 
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
try:
    WebDriverWait(driver, 10).until(EC.url_to_be("http://localhost:8081/rms/cdashboard.php"))
except Exception:
    print("Login failed or redirect URL mismatch!")
    driver.quit()
    exit()
    
driver.find_element(By.LINK_TEXT, "Add to Cart").click() 
WebDriverWait(driver, 5).until(EC.alert_is_present()).accept() 

driver.find_element(By.XPATH, "//a[@href='cart.php']").click()
WebDriverWait(driver, 10).until(EC.url_to_be("http://localhost:8081/rms/cart.php"))

address_box = driver.find_element(By.NAME, "location")
address_box.send_keys("kuratoli, dhaka") 
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
try:
    WebDriverWait(driver, 5).until(EC.alert_is_present()).accept()
    print("Order Placement Test Passed!")
except Exception:
    print("Order Placement Test Failed!")  
driver.quit()