from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

# Step 1: Setup Chrome Driver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.maximize_window()

# Step 2: Open your MERN app login page
driver.get("http://localhost:3000/login")

# Step 3: Wait until the email field is visible
wait = WebDriverWait(driver, 15)
email_field = wait.until(EC.presence_of_element_located((By.ID, "email")))
email_field.send_keys("admin@gmail.com")

# Step 4: Fill password and click login
driver.find_element(By.ID, "password").send_keys("12345")
driver.find_element(By.ID, "loginBtn").click()

# Step 5: Wait for dashboard to load
time.sleep(5)

# Step 6: Verify login success
if "Dashboard" in driver.page_source:
    print("✅ Admin login test passed!")
else:
    print("❌ Admin login test failed!")

# Step 7: Close browser
driver.quit()
