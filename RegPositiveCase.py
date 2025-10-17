from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://invu.ge")

# Wait for the registration link and click it
wait = WebDriverWait(driver, 15)
xpath = "//a[contains(text(),'რეგისტრაცია')]"
elem = wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
elem.click()

# Wait for the input field and enter 'გიორგი'
input_first_xpath = "//input[@id='firstName']"
input_first_elem = wait.until(EC.presence_of_element_located((By.XPATH, input_first_xpath)))
input_first_elem.send_keys("გიორგი")

# Wait for the last name field and enter 'ლალიაშვილი'
input_last_xpath = "//input[@id='lastName']"
input_last_elem = wait.until(EC.presence_of_element_located((By.XPATH, input_last_xpath)))
input_last_elem.send_keys("ლალიაშვილი")


# Wait for the email field and enter 'giorgi.qa.test@example.com'
input_email_xpath = "//input[@id='email']"
input_email_elem = wait.until(EC.presence_of_element_located((By.XPATH, input_email_xpath)))
input_email_elem.send_keys("giorgi.qa.test@example.com")

# Wait for the password field and enter 'QaTest@123'
input_password_xpath = "//input[@id='password']"
input_password_elem = wait.until(EC.presence_of_element_located((By.XPATH, input_password_xpath)))
input_password_elem.send_keys("QaTest@123")


# Wait for the confirm password field and enter 'QaTest@123'
input_confirm_xpath = "//input[@id='confirmPassword']"
input_confirm_elem = wait.until(EC.presence_of_element_located((By.XPATH, input_confirm_xpath)))
input_confirm_elem.send_keys("QaTest@123")

# Wait for the submit button and click it
submit_btn_xpath = "//button[@type='submit']"
submit_btn = wait.until(EC.element_to_be_clickable((By.XPATH, submit_btn_xpath)))
submit_btn.click()

print(driver.current_url)
input("Press Enter to close the browser...")
driver.quit()
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.get("https://invu.ge")

# Wait for the registration link and click it
wait = WebDriverWait(driver, 15)
xpath = "//a[contains(text(),'რეგისტრაცია')]"
elem = wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
elem.click()

# Wait for the input field and enter 'გიორგი'
input_first_xpath = "//input[@id='firstName']"
input_first_elem = wait.until(EC.presence_of_element_located((By.XPATH, input_first_xpath)))
input_first_elem.send_keys("გიორგი")

# Wait for the last name field and enter 'ლალიაშვილი'
input_last_xpath = "//input[@id='lastName']"
input_last_elem = wait.until(EC.presence_of_element_located((By.XPATH, input_last_xpath)))
input_last_elem.send_keys("ლალიაშვილი")

print(driver.current_url)
input("Press Enter to close the browser...")
driver.quit()
