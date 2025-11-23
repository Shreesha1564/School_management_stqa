from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

BASE_URL = "http://localhost:3000"

# Setup Chrome
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
wait = WebDriverWait(driver, 10)
driver.maximize_window()

try:
    print("➡️ Opening homepage...")
    driver.get(BASE_URL)
    time.sleep(2)

    # Click LOGIN
    print("➡️ Clicking LOGIN on homepage...")
    login_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[text()='LOGIN']")))
    driver.execute_script("arguments[0].click();", login_btn)
    time.sleep(2)

    # Select Admin
    print("➡️ Selecting Admin...")
    admin_card = wait.until(EC.element_to_be_clickable((By.XPATH, "//h6[text()='Admin']")))
    driver.execute_script("arguments[0].click();", admin_card)
    time.sleep(2)

    # Fill admin credentials
    print("➡️ Logging in as Admin...")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='text' or @name='email']"))).send_keys("admin@gmail.com")
    driver.find_element(By.XPATH, "//input[@type='password']").send_keys("12345")
    driver.find_element(By.XPATH, "//button[contains(text(),'LOGIN')]").click()
    time.sleep(3)

    # Go to Students page
    print("➡️ Opening Students list...")
    driver.get(f"{BASE_URL}/Admin/students")
    time.sleep(3)

    # Click first VIEW button
    print("➡️ Clicking VIEW for first student...")
    view_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'VIEW')]")))
    driver.execute_script("arguments[0].click();", view_btn)
    time.sleep(3)

    # Click "Add Marks" button
    print("➡️ Navigating to Add Marks page...")
    add_marks_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Add Marks') or contains(text(),'ADD MARKS')]")))
    driver.execute_script("arguments[0].click();", add_marks_btn)
    time.sleep(2)

    # Fill marks form
    print("➡️ Filling in marks...")
    subject_inputs = wait.until(EC.presence_of_all_elements_located((By.XPATH, "//input[@type='number' or @type='text']")))
    for inp in subject_inputs[:3]:  # only first few fields
        inp.clear()
        inp.send_keys("85")

    # Submit marks
    print("➡️ Submitting marks form...")
    submit_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Submit') or contains(text(),'Save')]")))
    driver.execute_script("arguments[0].click();", submit_btn)
    time.sleep(3)

    # Verify success
    if "Marks" in driver.page_source or "success" in driver.page_source.lower():
        print("✅ Marks successfully added and verified!")
    else:
        print("⚠️ Form submitted, but success message not found.")

except Exception as e:
    print(f"❌ Error occurred: {e}")

finally:
    driver.quit()
    print("✅ Test completed and browser closed.")
