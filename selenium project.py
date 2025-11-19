from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime
import os
import time
import sys
sys.stdout.reconfigure(encoding='utf-8')

# ---------- CONFIG ----------
URL = "https://v0-student-management-system-rho-jet.vercel.app/"
EMAIL = "amanpreet172004@gmail.com"     # 🔸 Replace with your actual faculty email
PASSWORD = "Aman@12"      # 🔸 Replace with your actual password
CHROMEDRIVER_PATH = "C:\\Users\\amanp\\Downloads\\chromedriver-win64\\chromedriver-win64\\chromedriver.exe"  # Adjust if needed
SCREENSHOT_DIR = "screenshots"
os.makedirs(SCREENSHOT_DIR, exist_ok=True)
# -----------------------------


# Setup Chrome
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(service=Service(CHROMEDRIVER_PATH), options=options)

try:
    
    driver.get(URL)
    wait = WebDriverWait(driver, 15)
    print("✅ Website opened")

    
    faculty_tab = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(), 'Faculty')]")))
    faculty_tab.click()
    print("✅ Selected Faculty login tab")

    
    email_input = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='email']")))
    password_input = driver.find_element(By.XPATH, "//input[@type='password']")

    email_input.send_keys(EMAIL)
    password_input.send_keys(PASSWORD)
    print("✅ Credentials entered")

    
    sign_in_btn = driver.find_element(By.XPATH, "//button[contains(text(), 'Sign In')]")
    sign_in_btn.click()
    print("✅ Sign In clicked")

    
    wait.until(EC.presence_of_element_located((By.XPATH, "//*[text()='Overview']")))
    time.sleep(2)

    
    menu_items = [
        "Overview",
        "Manage Students",
        "Upload Marks",
        "Assignments",
        "Attendance",
        "Profile"
    ]

    
    for item in menu_items:
        try:
            menu = wait.until(EC.element_to_be_clickable((By.XPATH, f"//*[text()='{item}']")))
            menu.click()
            time.sleep(2)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{item.replace(' ', '_')}_{timestamp}.png"
            path = os.path.join(SCREENSHOT_DIR, filename)
            driver.save_screenshot(path)
            print(f"📸 Screenshot saved for {item}: {path}")
        except Exception as e:
            print(f" Could not click {item}: {e}")

    print("\n All menu pages captured successfully!")

finally:
    driver.quit()
    print(" Browser closed")
