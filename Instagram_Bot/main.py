from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException
import time

# 🔐 Your credentials
SIMILAR_ACCOUNT = "soy_christian8888"
USERNAME = "aedhsrhr"
PASSWORD = "aergdhsrft"  # target account


class InstaBot:

    def __init__(self):
        options = webdriver.ChromeOptions()
        options.add_experimental_option("detach", True)
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_argument("--start-maximized")

        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
        self.wait = WebDriverWait(self.driver, 20)

    # 🔑 LOGIN FUNCTION
    def login(self):
        self.driver.get("https://www.instagram.com/")
        time.sleep(5)

        # ✅ Accept cookies (VERY IMPORTANT)
        try:
            cookies = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Allow')]"))
            )
            cookies.click()
        except:
            pass

        time.sleep(3)

        # ✅ Click login button (if present)
        try:
            login_btn = self.driver.find_element(By.XPATH, "//a[contains(@href,'/accounts/login')]")
            login_btn.click()
        except:
            pass

        time.sleep(5)

        # ✅ NOW find fields
        username = self.wait.until(
            EC.presence_of_element_located((By.NAME, "username"))
        )
        password = self.wait.until(
            EC.presence_of_element_located((By.NAME, "password"))
        )

        username.send_keys(USERNAME)
        password.send_keys(PASSWORD)
        password.send_keys(Keys.ENTER)

        time.sleep(5)

        # Handle popups
        self.handle_popups()

    # ⚠️ HANDLE POPUPS (SAVE LOGIN / NOTIFICATIONS)
    def handle_popups(self):
        try:
            not_now = self.wait.until(
                EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Not Now')]"))
            )
            not_now.click()
        except:
            pass

        time.sleep(3)

        try:
            not_now2 = self.driver.find_element(By.XPATH, "//button[contains(text(),'Not Now')]")
            not_now2.click()
        except:
            pass

    # 👥 OPEN FOLLOWERS LIST
    def find_followers(self):
        self.driver.get(f"https://www.instagram.com/{SIMILAR_ACCOUNT}/")
        time.sleep(5)

        followers_link = self.wait.until(
            EC.presence_of_element_located((By.PARTIAL_LINK_TEXT, "followers"))
        )
        followers_link.click()

        time.sleep(5)

        # Scroll followers popup
        modal = self.wait.until(
            EC.presence_of_element_located((By.XPATH, "//div[@role='dialog']//ul"))
        )

        for i in range(10):
            self.driver.execute_script(
                "arguments[0].scrollTop = arguments[0].scrollHeight", modal
            )
            time.sleep(2)

    # ➕ FOLLOW USERS
    def follow(self):
        buttons = self.driver.find_elements(By.XPATH, "//button[text()='Follow']")

        for button in buttons:
            try:
                self.driver.execute_script("arguments[0].click();", button)
                time.sleep(2)
            except ElementClickInterceptedException:
                try:
                    cancel = self.driver.find_element(By.XPATH, "//button[text()='Cancel']")
                    cancel.click()
                except:
                    pass


# 🚀 RUN BOT
bot = InstaBot()
bot.login()
bot.find_followers()
bot.follow()

input("Press Enter to close...")

