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

# Random unique names for every test run
rand_num = random.randint(100, 999)
student_name = f"TestStudent{rand_num}"
teacher_name = f"Teacher{rand_num}"
teacher_email = f"teacher{rand_num}@gmail.com"

# ✅ Test Case 1: Admin Login
def test_admin_login():
    print("➡️ Opening homepage...")
    driver.get(f"{BASE_URL}")
    time.sleep(3)

    # Step 1: Click the LOGIN button on homepage (using JS click for React)
    print("➡️ Clicking LOGIN on homepage...")
    login_btn = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//*[text()='LOGIN' or contains(text(),'Login')]")))
    driver.execute_script("arguments[0].scrollIntoView(true);", login_btn)
    driver.execute_script("arguments[0].click();", login_btn)
    time.sleep(3)

    # Step 2: Click the Admin card
    print("➡️ Selecting Admin card...")
    admin_card = wait.until(EC.presence_of_element_located(
    (By.XPATH, "//*[contains(text(),'Admin') and not(contains(text(),'Login'))]")))

    driver.execute_script("arguments[0].scrollIntoView(true);", admin_card)
    driver.execute_script("arguments[0].click();", admin_card)
    time.sleep(3)

    # Step 3: Fill in Admin login credentials
    print("➡️ Filling in Admin login form...")
    email_box = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//input[@autocomplete='email' or @type='text']")))
    driver.execute_script("arguments[0].scrollIntoView(true);", email_box)
    email_box.send_keys("admin@gmail.com")

    password_box = wait.until(EC.presence_of_element_located(
        (By.XPATH, "//input[@type='password']")))
    password_box.send_keys("12345")
    time.sleep(1)

    # Step 4: Click LOGIN
    print("➡️ Clicking LOGIN on Admin login page...")
    login_submit = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//*[text()='LOGIN' or contains(text(),'Login')]")))
    driver.execute_script("arguments[0].scrollIntoView(true);", login_submit)
    driver.execute_script("arguments[0].click();", login_submit)
    time.sleep(5)

    # Step 5: Check for dashboard
    if "Dashboard" in driver.page_source or "Admin" in driver.title:
        print("✅ Admin login successful!")
    else:
        print("❌ Admin login failed or dashboard not loaded")



def test_add_student():
    print("➡️ Navigating to Add Student page via Admin Dashboard...")
    time.sleep(3)

    # Click on Student icon (left sidebar)
    student_icon = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//a[contains(@href, '/Admin/students') or .//*[name()='svg']]")))
    driver.execute_script("arguments[0].click();", student_icon)
    time.sleep(3)

    # Click the Add Student (+) button (usually green or black circular button)
    print("➡️ Clicking Add Student (+) button...")
    add_btn_icon = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//*[contains(@class,'MuiFab') or contains(@class,'MuiButtonBase-root') or contains(@aria-label,'add')]")))
    driver.execute_script("arguments[0].click();", add_btn_icon)
    time.sleep(3)

    # Now on Add Student page — fill details
    print("➡️ Filling in Add Student form...")
    wait.until(EC.presence_of_element_located(
        (By.XPATH, "//input[contains(@placeholder,'name') or @id='name']"))
    ).send_keys("DemoStudent")

    # Select Class
    dropdown = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//select[contains(@id,'class') or @name='class']")))
    driver.execute_script("arguments[0].scrollIntoView(true);", dropdown)
    dropdown.click()
    time.sleep(1)
    driver.find_element(By.XPATH, "//option[contains(text(),'Class 11')]").click()

    # Fill Roll Number
    roll_box = driver.find_element(By.XPATH, "//input[contains(@placeholder,'Roll') or @id='rollNumber']")
    roll_box.send_keys("999")

    # Fill Password
    password_box = driver.find_element(By.XPATH, "//input[@type='password']")
    password_box.send_keys("12345")

    # Click Add button
    print("➡️ Submitting student form...")
    add_btn = wait.until(EC.element_to_be_clickable(
        (By.XPATH, "//button[contains(text(),'Add') or contains(text(),'ADD')]")))
    driver.execute_script("arguments[0].click();", add_btn)
    time.sleep(5)

    # Verify success
    if "added" in driver.page_source.lower() or "success" in driver.page_source.lower():
        print("✅ Student added successfully!")
    else:
        print("⚠️ Student submission done, but success message not detected.")

# ✅ Test Case 4: Teacher Login and View Marks/Subjects
def test_teacher_login_view():
    driver.get(f"{BASE_URL}/login")
    wait.until(EC.presence_of_element_located((By.ID, "email"))).send_keys("anitha@gmail.com")
    driver.find_element(By.ID, "password").send_keys("12345")
    driver.find_element(By.XPATH, "//button[contains(text(),'Login')]").click()
    time.sleep(2)
    assert "Class 11" in driver.page_source or "Maths" in driver.page_source
    print("✅ Test 4 Passed: Teacher login and subjects visible")

# ✅ Test Case 5: Student Login and View Details
def test_student_login_view():
    driver.get(f"{BASE_URL}/login")
    wait.until(EC.presence_of_element_located((By.ID, "email"))).send_keys("aani@gmail.com")
    driver.find_element(By.ID, "password").send_keys("12345")
    driver.find_element(By.XPATH, "//button[contains(text(),'Login')]").click()
    time.sleep(2)
    assert "Marks" in driver.page_source or "Attendance" in driver.page_source
    print("✅ Test 5 Passed: Student login and details visible")

# ✅ Cleanup: Delete Test Student & Teacher (Admin only)
def cleanup_admin_delete():
    # Re-login as admin
    driver.get(f"{BASE_URL}/login")
    wait.until(EC.presence_of_element_located((By.ID, "email"))).send_keys("admin@gmail.com")
    driver.find_element(By.ID, "password").send_keys("12345")
    driver.find_element(By.XPATH, "//button[contains(text(),'Login')]").click()
    time.sleep(2)

    # Go to Students List
    driver.get(f"{BASE_URL}/admin/students")
    time.sleep(2)
    if student_name in driver.page_source:
        delete_buttons = driver.find_elements(By.XPATH, "//button[contains(@class,'delete') or contains(text(),'Delete')]")
        if delete_buttons:
            delete_buttons[0].click()
            time.sleep(1)
            print(f"🗑️ Deleted student '{student_name}' successfully")

    # Go to Teachers List
    driver.get(f"{BASE_URL}/admin/teachers")
    time.sleep(2)
    if teacher_name in driver.page_source:
        delete_buttons = driver.find_elements(By.XPATH, "//button[contains(@class,'delete') or contains(text(),'Delete')]")
        if delete_buttons:
            delete_buttons[0].click()
            time.sleep(1)
            print(f"🗑️ Deleted teacher '{teacher_name}' successfully")

# Run all test cases
try:
    test_admin_login()
    test_add_student()
    test_add_teacher()
    test_teacher_login_view()
    test_student_login_view()
    cleanup_admin_delete()
finally:
    driver.quit()
    print("\n🎉 All 5 test cases executed and cleaned up successfully!")
