from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- Initialize driver ---
driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://invu.ge")

wait = WebDriverWait(driver, 20)

# --- Login ---
login_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(@class, 'desktop-login') and contains(text(),'შესვლა')]")))
login_btn.click()

email = wait.until(EC.visibility_of_element_located((By.ID, "email")))
email.clear()
email.send_keys("giorgi.qa.test@example.com")

password = wait.until(EC.visibility_of_element_located((By.ID, "password")))
password.clear()
password.send_keys("QaTest@123")

submit = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']")))
submit.click()

wait.until(EC.url_changes("https://invu.ge/login"))

# --- Amber paragraph click (optional) ---
try:
    amber = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//p[@class='text-amber-100 text-sm']")))
    driver.execute_script("arguments[0].click();", amber)
except:
    pass

# --- Template selection ---
try:
    template = WebDriverWait(driver, 15).until(EC.element_to_be_clickable((By.XPATH, "//div[@aria-label='Select Simple Wedding template']")))
    driver.execute_script("arguments[0].scrollIntoView(true);", template)
    driver.execute_script("arguments[0].click();", template)
except:
    pass

# --- Form filling ---
# Title
title = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='მაგალითად, ემა და ნოას ქორწილი']")))
driver.execute_script("arguments[0].scrollIntoView(true);", title)
title.clear()
title.send_keys("ანის და გიოს ქორწილი")

# Date
date = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@type='date']")))
driver.execute_script("arguments[0].scrollIntoView(true);", date)
date.clear()
date.send_keys("12122025")

# Time
time_field = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@type='time']")))
driver.execute_script("arguments[0].scrollIntoView(true);", time_field)
time_field.clear()
time_field.send_keys("12:12")

# Location
location = wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='მაგალითად, ცენტრალური პარკი, ნიუ-იორკი']")))
driver.execute_script("arguments[0].scrollIntoView(true);", location)
location.clear()
location.send_keys("Tbilisi")

# Message
message = wait.until(EC.visibility_of_element_located((By.XPATH, "//textarea[@placeholder='დაამატეთ პერსონალური შეტყობინება თქვენი სტუმრებისთვის...']")))
driver.execute_script("arguments[0].scrollIntoView(true);", message)
message.clear()
message.send_keys("Welcome")

# --- Click the final submit button ---
submit_invitation_btn_xpath = "//button[@class='flex-1 bg-gradient-to-r from-primary-500 to-secondary-500 hover:from-primary-600 hover:to-secondary-600 disabled:from-gray-400 disabled:to-gray-500 text-white font-semibold py-3 px-6 rounded-lg transition-all duration-200 transform hover:scale-105 disabled:hover:scale-100 disabled:cursor-not-allowed']"

submit_invitation_btn = wait.until(EC.element_to_be_clickable((By.XPATH, submit_invitation_btn_xpath)))
driver.execute_script("arguments[0].scrollIntoView(true);", submit_invitation_btn)
submit_invitation_btn.click()

print("✅ Invitation submitted successfully!")

input("Press Enter to close browser...")
driver.quit()
