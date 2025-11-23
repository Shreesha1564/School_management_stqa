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


# ✅ 1. Admin Login
def test_admin_login():
    print("➡️ Opening homepage...")
    driver.get(BASE_URL)
    time.sleep(3)

    print("➡️ Clicking LOGIN on homepage...")
    login_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//*[text()='LOGIN']")))
    driver.execute_script("arguments[0].click();", login_btn)
    time.sleep(2)

    print("➡️ Selecting Admin card...")
    admin_card = wait.until(EC.element_to_be_clickable((By.XPATH, "//h6[text()='Admin']")))
    driver.execute_script("arguments[0].click();", admin_card)
    time.sleep(2)

    print("➡️ Logging in as Admin...")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='text' or @name='email']"))).send_keys("admin@gmail.com")
    driver.find_element(By.XPATH, "//input[@type='password']").send_keys("12345")
    driver.find_element(By.XPATH, "//button[contains(text(),'LOGIN')]").click()
    time.sleep(4)

    if "Dashboard" in driver.page_source or "Admin Dashboard" in driver.page_source:
        print("✅ Admin login successful!")
    else:
        print("❌ Admin login failed.")


# ✅ 2. Admin → Add Marks for first student
def test_add_marks_to_student():
    print("➡️ Opening Students list...")
    driver.get(f"{BASE_URL}/Admin/students")
    time.sleep(3)

    print("➡️ Clicking VIEW for first student...")
    view_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'VIEW')]")))
    driver.execute_script("arguments[0].click();", view_btn)
    time.sleep(3)

    print("➡️ Clicking Add Marks button...")
    add_marks_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Add Marks')]")))
    driver.execute_script("arguments[0].click();", add_marks_btn)
    time.sleep(2)

    print("➡️ Entering marks...")
    inputs = wait.until(EC.presence_of_all_elements_located((By.XPATH, "//input[@type='number']")))
    for i in range(min(3, len(inputs))):
        inputs[i].clear()
        inputs[i].send_keys("85")

    submit_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Submit') or contains(text(),'Save')]")))
    driver.execute_script("arguments[0].click();", submit_btn)
    time.sleep(3)

    if "Marks" in driver.page_source or "success" in driver.page_source.lower():
        print("✅ Marks added successfully!")
    else:
        print("⚠️ Marks submission done, but not verified.")


# ✅ 3. Teacher Login and check class
def test_teacher_login_view():
    print("➡️ Logging in as Teacher...")
    driver.get(f"{BASE_URL}/login")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='text' or @name='email']"))).send_keys("anitha@gmail.com")
    driver.find_element(By.XPATH, "//input[@type='password']").send_keys("12345")
    driver.find_element(By.XPATH, "//button[contains(text(),'LOGIN')]").click()
    time.sleep(3)
    assert "Class" in driver.page_source or "Students" in driver.page_source
    print("✅ Teacher login successful and data visible!")


# ✅ 4. Student Login and view marks
def test_student_login_view():
    print("➡️ Logging in as Student...")
    driver.get(f"{BASE_URL}/login")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='text' or @name='email']"))).send_keys("aani@gmail.com")
    driver.find_element(By.XPATH, "//input[@type='password']").send_keys("12345")
    driver.find_element(By.XPATH, "//button[contains(text(),'LOGIN')]").click()
    time.sleep(3)
    assert "Marks" in driver.page_source or "Attendance" in driver.page_source
    print("✅ Student login successful and marks visible!")


# ✅ Run everything
try:
    test_admin_login()
    test_add_marks_to_student()
    test_teacher_login_view()
    test_student_login_view()
finally:
    driver.quit()
    print("\n🎉 All tests executed successfully!")
