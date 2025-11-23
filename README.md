# MERN School Management System with Selenium Automation

## 📘 Overview

This project is a **Full Stack MERN (MongoDB, Express, React, Node)** School Management System integrated with **Selenium** automation for testing and workflow automation.

The Selenium scripts perform automated testing of key web functionalities such as admin login, adding students and teachers, verifying teacher/student logins, and cleaning up test data.

---

## ⚙️ Project Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Yogndrr/MERN-School-Management-System.git
cd MERN-School-Management-System
clone the current repo for complete selenium web automation work
```

---

### 2️⃣ Backend Setup

Navigate to the backend directory and install dependencies:

```bash
cd backend
npm install
```

Create a **.env** file inside `/backend` with the following:

```env
MONGO_URL=mongodb://127.0.0.1/school
PORT=5000
```

Then start the backend server:

```bash
npm start
```

If everything is correct, you’ll see:

```
Connected to MongoDB
Server started at port no. 5000
```

---

### 3️⃣ Frontend Setup

Open a new terminal and run:

```bash
cd frontend
npm install
npm start
```

This will start the React app on **[http://localhost:3000](http://localhost:3000)**.

You should see the homepage with login options for Admin, Teacher, and Student.

---

### 4️⃣ Selenium Automation Setup

Open another terminal for Selenium automation:

```bash
cd selenium
pip install selenium webdriver-manager
```

Then run the automation script:

```bash
python school_system_full_test.py
```

---

## 🤖 Selenium Test Flow

### Test Case 1️⃣: **Admin Login**

* Opens the homepage (`http://localhost:3000`)
* Clicks **LOGIN**
* Selects **Admin**
* Logs in using credentials:

  ```
  Email: admin@gmail.com
  Password: 12345
  ```
* Verifies that the admin dashboard loads successfully.

---

### Test Case 2️⃣: **Add Student**

* Navigates to `/Admin/addstudents`
* Adds a new student with random name, roll number, and password.
* Confirms student is successfully added.

---

### Test Case 3️⃣: **Add Teacher**

* Navigates through:

  * `/Admin/teachers`
  * `/Admin/teachers/chooseclass`
  * `/Admin/teachers/choosesubject/6922957e3b8bb7c385c74c90`
  * `/Admin/teachers/addteacher/692296553b8bb7c385c74cc4`
* Adds a teacher with unique email and password.
* Confirms teacher is successfully registered.

---

### Test Case 4️⃣: **Teacher Login and View Dashboard**

* Logs in as existing teacher:

  ```
  Email: anitha@gmail.com
  Password: 12345
  ```
* Verifies that subjects and assigned class are visible (e.g., Class 11 / Maths).

---

### Test Case 5️⃣: **Student Login and View Details**

* Logs in as existing student:

  ```
  Email: aani@gmail.com
  Password: 12345
  ```
* Verifies that marks or attendance data is visible on student dashboard.

---

### 🧹 Cleanup (Post-Execution)

* Logs back in as Admin.
* Navigates to `/Admin/students` and `/Admin/teachers`.
* Deletes the added student and teacher automatically to maintain a clean database.

---

## ✅ Successful Execution Output

When all tests pass, you’ll see:

```
✅ Admin login successful!
✅ Student 'AutoStudent123' added successfully!
✅ Teacher 'AutoTeacher123' added successfully!
✅ Teacher login successful!
✅ Student login successful!
🗑️ Deleted student 'AutoStudent123' successfully
🗑️ Deleted teacher 'AutoTeacher123' successfully
🎉 All 5 test cases executed successfully and cleaned up!
```

---

## 🧠 Features Automated by Selenium

* Multi-step form handling (login, registration, navigation)
* Dynamic React element detection
* Auto data entry (students, teachers)
* Validation and success assertions
* Auto cleanup for test data

---

## ⚡ Tech Stack

**Frontend:** React + Material UI
**Backend:** Node.js + Express.js
**Database:** MongoDB
**Testing:** Selenium (Python)
**Driver Management:** webdriver-manager

---

## 🚀 Tips

* Ensure **MongoDB** is running locally (`mongod` command).
* Always start **backend first**, then **frontend**, and finally **selenium**.
* You can modify test emails or names to match your app structure.

---

### 👩‍💻 Author

Developed with ❤️ and automated using Selenium for full end-to-end testing.
