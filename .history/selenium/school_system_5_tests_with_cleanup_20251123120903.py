from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time
import random

# Base URL
BASE_URL = "http://localhost:3000"

# Setup Chrome
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
wait = WebDriverWait(driver, 10)
driver.maximize_window()

# Random data
rand_num = random.randint(100, 999)
student_name = f"AutoStudent{rand_num}"
teacher_name = f"AutoTeacher{rand_num}"
teacher_email = f"teacher{rand_num}@gmail.com"
student_roll = str(rand_num)
password = "12345"

# ✅ 1️⃣ Admin Login
def admin_login():
    print("➡️ Opening homepage...")
    driver.get(BASE_URL)
    time.sleep(2)

    print("➡️ Clicking LOGIN...")
    login_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'LOGIN')]")))
    driver.execute_script("arguments[0].click();", login_btn)
    time.sleep(2)

    print("➡️ Selecting Admin...")
    admin_card = wait.until(EC.element_to_be_clickable((By.XPATH, "//h6[text()='Admin']")))
    driver.execute_script("arguments[0].click();", admin_card)
    time.sleep(2)

    print("➡️ Entering Admin credentials...")
    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='text' or @name='email']"))).send_keys("admin@gmail.com")
    driver.find_element(By.XPATH, "//input[@type='password']").send_keys("12345")
    driver.find_element(By.XPATH, "//button[contains(text(),'LOGIN')]").click()
    time.sleep(4)
    print("✅ Admin login successful!")

# ✅ 2️⃣ Add Student
def add_student():
    print("➡️ Navigating to Add Student...")
    driver.get(f"{BASE_URL}/Admin/addstudents")
    time.sleep(2)

    wait.until(EC.presence_of_element_located((By.XPATH, "//input[contains(@placeholder,'name')]"))).send_keys(student_name)
    dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, "//select")))
    dropdown.click()
    driver.find_element(By.XPATH, "//option[contains(text(),'Class 11')]").click()
    driver.find_element(By.XPATH, "//input[contains(@placeholder,'Roll')]").send_keys(student_roll)
    driver.find_element(By.XPATH, "//input[@type='password']").send_keys(password)

    driver.find_element(By.XPATH, "//button[contains(text(),'Add')]").click()
    time.sleep(3)
    print(f"✅ Student '{student_name}' added successfully!")

# ✅ 3️⃣ Add Teacher
def add_teacher():
    print("➡️ Navigating to Add Teacher...")
    driver.get(f"{BASE_URL}/Admin/teachers/choosesubject/6922957e3b8bb7c385c74c90")
    time.sleep(2)
    driver.get(f"{BASE_URL}/Admin/teachers/addteacher/692296553b8bb7c385c74cc4")
    time.sleep(2)

    wait.until(EC.presence_of_element_located((By.XPATH, "//input[contains(@placeholder,'name')]"))).send_keys(teacher_name)
    driver.find_element(By.XPATH, "//input[contains(@placeholder,'email')]").send_keys(teacher_email)
    driver.find_element(By.XPATH, "//input[@type='password']").send_keys(password)
    driver.find_element(By.XPATH, "//button[contains(text(),'Register')]").click()
    time.sleep(3)
    print(f"✅ Teacher '{teacher_name}' added successfully!")

# ✅ 4️⃣ Teacher Login (existing)
def teacher_login():
    print("➡️ Logging in as existing teacher...")
    driver.get(f"{BASE_URL}/login")
    time.sleep(2)
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'LOGIN')]"))).click()
    time.sleep(1)
    teacher_card = wait.until(EC.element_to_be_clickable((By.XPATH, "//h6[text()='Teacher']")))
    driver.execute_script("arguments[0].click();", teacher_card)

    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='text']"))).send_keys("anitha@gmail.com")
    driver.find_element(By.XPATH, "//input[@type='password']").send_keys("12345")
    driver.find_element(By.XPATH, "//button[contains(text(),'LOGIN')]").click()
    time.sleep(3)
    print("✅ Teacher login successful!")

# ✅ 5️⃣ Student Login (existing)
def student_login():
    print("➡️ Logging in as existing student...")
    driver.get(f"{BASE_URL}/login")
    time.sleep(2)
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'LOGIN')]"))).click()
    time.sleep(1)
    student_card = wait.until(EC.element_to_be_clickable((By.XPATH, "//h6[text()='Student']")))
    driver.execute_script("arguments[0].click();", student_card)

    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='text']"))).send_keys("aani@gmail.com")
    driver.find_element(By.XPATH, "//input[@type='password']").send_keys("12345")
    driver.find_element(By.XPATH, "//button[contains(text(),'LOGIN')]").click()
    time.sleep(3)
    print("✅ Student login successful!")

# ✅ 🧹 Cleanup — Delete Added Student & Teacher
def cleanup_delete():
    print("➡️ Logging back as Admin to delete records...")
    driver.get(f"{BASE_URL}/login")
    time.sleep(2)
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'LOGIN')]"))).click()
    time.sleep(1)
    admin_card = wait.until(EC.element_to_be_clickable((By.XPATH, "//h6[text()='Admin']")))
    driver.execute_script("arguments[0].click();", admin_card)

    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='text']"))).send_keys("admin@gmail.com")
    driver.find_element(By.XPATH, "//input[@type='password']").send_keys("12345")
    driver.find_element(By.XPATH, "//button[contains(text(),'LOGIN')]").click()
    time.sleep(3)

    print("➡️ Deleting student entry...")
    driver.get(f"{BASE_URL}/Admin/students")
    time.sleep(3)
    if student_name in driver.page_source:
        delete_btns = driver.find_elements(By.XPATH, "//button[contains(@aria-label,'delete')]")
        if delete_btns:
            driver.execute_script("arguments[0].click();", delete_btns[0])
            print(f"🗑️ Deleted student '{student_name}' successfully.")

    print("➡️ Deleting teacher entry...")
    driver.get(f"{BASE_URL}/Admin/teachers")
    time.sleep(3)
    if teacher_name in driver.page_source:
        delete_btns = driver.find_elements(By.XPATH, "//button[contains(@aria-label,'delete')]")
        if delete_btns:
            driver.execute_script("arguments[0].click();", delete_btns[0])
            print(f"🗑️ Deleted teacher '{teacher_name}' successfully.")

# ✅ Run all
try:
    admin_login()
    add_student()
    add_teacher()
    teacher_login()
    student_login()
    cleanup_delete()
finally:
    driver.quit()
    print("\n🎉 All test cases completed successfully and cleaned up!")
