from selenium import webdriver
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome() 
driver.get("http://localhost:8081/rms/index.php") 

driver.find_element(By.NAME, "email").send_keys("syedarukaiya989@gmail.com") 
driver.find_element(By.NAME, "password").send_keys("asdf1234@") 
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

expected_login_url = "http://localhost:8081/rms/cdashboard.php" 
WebDriverWait(driver, 10).until(EC.url_to_be(expected_login_url))

driver.find_element(By.LINK_TEXT, "Add to Cart").click()
try:
    WebDriverWait(driver, 5).until(EC.alert_is_present())
    
    alert = driver.switch_to.alert
    alert_text = alert.text
    
    assert "added to cart" in alert_text.lower(), "Alert message content is incorrect."
    
    alert.accept() 
    print("Add to Cart Test Passed!")

except Exception as e:
    print(f"Add to Cart Test Failed!")
    
driver.quit()