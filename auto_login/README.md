# Auto-Bot-Login
Selenium-based Python login automation supporting both password authentication workflows.
# 🔐 Selenium Auto Login

A simple Python Selenium project that automates the login process on a website using a username/email and password.

The program opens a Chrome browser, navigates to the login page, enters the user's credentials, clicks the login button, and keeps the browser open until the user chooses to close it.

---

## 🚀 Features

- 🌐 Opens a website automatically using Selenium
- 👤 Accepts username/email from the user
- 🔑 Accepts password securely using `getpass`
- ✍️ Automatically enters login credentials
- 🔘 Automatically clicks the login button
- ⏳ Uses `WebDriverWait` to wait for webpage elements
- 🖥️ Uses Google Chrome with Selenium WebDriver
- ⏸️ Keeps the browser open until the user presses Enter

---

## 🛠️ Technologies Used

- Python
- Selenium
- Google Chrome
- Chrome WebDriver

---

## 📁 Project Structure

```text
Python_projects/
│
├── auto_login/
│   └── auto_bot_login.py
│
└── README.md