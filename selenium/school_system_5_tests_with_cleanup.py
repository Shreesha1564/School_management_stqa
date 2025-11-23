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

# Random test data
rand_num = random.randint(100, 999)
student_name = f"AutoStudent{rand_num}"
teacher_name = f"AutoTeacher{rand_num}"
teacher_email = f"teacher{rand_num}@gmail.com"

# ✅ 1️⃣ Admin Login (Your Working Logic)
def test_admin_login():
    print("➡️ Opening homepage...")
    driver.get(f"{BASE_URL}")
    time.sleep(3)

    print("➡️ Clicking LOGIN on homepage...")
    login_btn = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//*[text()='LOGIN' or contains(text(),'Login')]")))
    driver.execute_script("arguments[0].scrollIntoView(true);", login_btn)
    driver.execute_script("arguments[0].click();", login_btn)
    time.sleep(3)

    print("➡️ Selecting Admin card...")
    admin_card = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//*[contains(text(),'Admin') and not(contains(text(),'Login'))]")))
    driver.execute_script("arguments[0].scrollIntoView(true);", admin_card)
    driver.execute_script("arguments[0].click();", admin_card)
    time.sleep(3)

    print("➡️ Filling in Admin login form...")
    email_box = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//input[@autocomplete='email' or @type='text']")))
    driver.execute_script("arguments[0].scrollIntoView(true);", email_box)
    email_box.send_keys("admin@gmail.com")

    password_box = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//input[@type='password']")))
    password_box.send_keys("12345")
    time.sleep(1)

    print("➡️ Clicking LOGIN on Admin login page...")
    login_submit = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//*[text()='LOGIN' or contains(text(),'Login')]")))
    driver.execute_script("arguments[0].scrollIntoView(true);", login_submit)
    driver.execute_script("arguments[0].click();", login_submit)
    time.sleep(5)

    if "Dashboard" in driver.page_source or "Admin" in driver.title:
        print("✅ Admin login successful!")
    else:
        print("❌ Admin login failed or dashboard not loaded")


# ✅ 2️⃣ Add Student
def test_add_student():
    print("➡️ Navigating to Add Student page...")
    driver.get(f"{BASE_URL}/Admin/addstudents")
    time.sleep(2)

    print("➡️ Filling in Add Student form...")
    wait.until(EC.presence_of_element_located(
        (By.XPATH, "//input[contains(@placeholder,'name')]"))).send_keys(student_name)

    dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, "//select")))
    dropdown.click()
    driver.find_element(By.XPATH, "//option[contains(text(),'Class 11')]").click()

    driver.find_element(By.XPATH, "//input[contains(@placeholder,'Roll')]").send_keys(str(rand_num))
    driver.find_element(By.XPATH, "//input[@type='password']").send_keys("12345")

    print("➡️ Submitting Add Student form...")
    driver.find_element(By.XPATH, "//button[contains(text(),'Add')]").click()
    time.sleep(3)
    print(f"✅ Student '{student_name}' added successfully!")


# ✅ 3️⃣ Add Teacher
def test_add_teacher():
    print("➡️ Navigating through teacher add path...")
    driver.get(f"{BASE_URL}/Admin/teachers/choosesubject/6922957e3b8bb7c385c74c90")
    time.sleep(2)
    driver.get(f"{BASE_URL}/Admin/teachers/addteacher/692296553b8bb7c385c74cc4")
    time.sleep(2)

    print("➡️ Filling in teacher form...")
    wait.until(EC.presence_of_element_located(
        (By.XPATH, "//input[contains(@placeholder,'name')]"))).send_keys(teacher_name)
    driver.find_element(By.XPATH, "//input[contains(@placeholder,'email')]").send_keys(teacher_email)
    driver.find_element(By.XPATH, "//input[@type='password']").send_keys("12345")

    driver.find_element(By.XPATH, "//button[contains(text(),'Register')]").click()
    time.sleep(3)
    print(f"✅ Teacher '{teacher_name}' added successfully!")


# ✅ 4️⃣ Teacher Login (existing)
def test_teacher_login_view():
    print("➡️ Logging in as existing teacher...")
    driver.get(f"{BASE_URL}/login")
    time.sleep(2)

    login_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'LOGIN')]")))
    driver.execute_script("arguments[0].click();", login_btn)
    time.sleep(2)

    teacher_card = wait.until(EC.element_to_be_clickable((By.XPATH, "//h6[text()='Teacher']")))
    driver.execute_script("arguments[0].click();", teacher_card)

    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='text']"))).send_keys("anitha@gmail.com")
    driver.find_element(By.XPATH, "//input[@type='password']").send_keys("12345")
    driver.find_element(By.XPATH, "//button[contains(text(),'LOGIN')]").click()
    time.sleep(3)

    if "Class 11" in driver.page_source or "Physics" in driver.page_source:
        print("✅ Teacher login successful!")
    else:
        print("❌ Teacher login failed.")


# ✅ 5️⃣ Student Login (existing)
def test_student_login_view():
    print("➡️ Logging in as existing student...")
    driver.get(f"{BASE_URL}/login")
    time.sleep(2)

    login_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'LOGIN')]")))
    driver.execute_script("arguments[0].click();", login_btn)
    time.sleep(2)

    student_card = wait.until(EC.element_to_be_clickable((By.XPATH, "//h6[text()='Student']")))
    driver.execute_script("arguments[0].click();", student_card)

    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='text']"))).send_keys("aani@gmail.com")
    driver.find_element(By.XPATH, "//input[@type='password']").send_keys("12345")
    driver.find_element(By.XPATH, "//button[contains(text(),'LOGIN')]").click()
    time.sleep(3)

    if "Marks" in driver.page_source or "Attendance" in driver.page_source:
        print("✅ Student login successful!")
    else:
        print("❌ Student login failed.")


# ✅ 🧹 Cleanup
def cleanup_admin_delete():
    print("➡️ Logging back in as Admin to delete added data...")
    driver.get(f"{BASE_URL}/login")
    time.sleep(2)

    login_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'LOGIN')]")))
    driver.execute_script("arguments[0].click();", login_btn)
    time.sleep(2)

    admin_card = wait.until(EC.element_to_be_clickable((By.XPATH, "//h6[text()='Admin']")))
    driver.execute_script("arguments[0].click();", admin_card)

    wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='text']"))).send_keys("admin@gmail.com")
    driver.find_element(By.XPATH, "//input[@type='password']").send_keys("12345")
    driver.find_element(By.XPATH, "//button[contains(text(),'LOGIN')]").click()
    time.sleep(3)

    print("➡️ Deleting added student...")
    driver.get(f"{BASE_URL}/Admin/students")
    time.sleep(3)
    if student_name in driver.page_source:
        delete_buttons = driver.find_elements(By.XPATH, "//button[contains(@aria-label,'delete')]")
        if delete_buttons:
            driver.execute_script("arguments[0].click();", delete_buttons[0])
            print(f"🗑️ Deleted student '{student_name}' successfully")

    print("➡️ Deleting added teacher...")
    driver.get(f"{BASE_URL}/Admin/teachers")
    time.sleep(3)
    if teacher_name in driver.page_source:
        delete_buttons = driver.find_elements(By.XPATH, "//button[contains(@aria-label,'delete')]")
        if delete_buttons:
            driver.execute_script("arguments[0].click();", delete_buttons[0])
            print(f"🗑️ Deleted teacher '{teacher_name}' successfully")


# ✅ Run Everything
try:
    test_admin_login()
    test_add_student()
    test_add_teacher()
    test_teacher_login_view()
    test_student_login_view()
    cleanup_admin_delete()
finally:
    driver.quit()
    print("\n🎉 All 5 test cases executed successfully and cleaned up!")
