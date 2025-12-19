from selenium import webdriver
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome() 
driver.get("http://localhost:8081/rms/customer_register.php") 

driver.find_element(By.ID, "fullname").send_keys("Fahmida Testing") 
driver.find_element(By.ID, "email").send_keys("testing2@gmail.com") 
driver.find_element(By.ID, "phone").send_keys("01234567890") 
test_password = "asdf@123"
driver.find_element(By.ID, "password").send_keys(test_password) 
driver.find_element(By.ID, "cpassword").send_keys(test_password) 

driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

expected_success_url = "http://localhost:8081/rms/customer_register_action.php"
expected_message = "Registration Successfully!!" 

try:
    WebDriverWait(driver, 10).until(
        EC.url_to_be(expected_success_url)
    )
    
    page_content = driver.page_source
    assert expected_message in page_content, f"Expected message check failed!"

    print("Registration Test Passed!")

except Exception as e:
    print(f"Registration Test Failed! Error: {e}")
    
driver.quit()

