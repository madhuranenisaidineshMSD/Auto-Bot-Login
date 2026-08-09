from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from getpass import getpass


def bot_login(username, password, url):

    driver = webdriver.Chrome()

    driver.get(url)

    wait = WebDriverWait(driver, 10)

    # Username / email field
    username_box = wait.until(
        EC.visibility_of_element_located((By.ID, "login_field"))
    )

    username_box.send_keys(username)

    # Password field
    password_box = wait.until(
        EC.visibility_of_element_located((By.ID, "password"))
    )

    password_box.send_keys(password)

    # Login button
    login_button = wait.until(
        EC.element_to_be_clickable((By.NAME, "commit"))
    )

    login_button.click()

    input("\nPress Enter to close the browser...")

    driver.quit()


my_username = input("Enter your username: ")
my_password = getpass("Enter your password: ")
URL = input("Enter the URL of the login page: ")

bot_login(my_username, my_password, URL)