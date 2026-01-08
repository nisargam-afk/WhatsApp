import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from pages.login_pages import WhatsAppLoginPage

class LoginActions:
    def __init__(self, driver):
        self.driver = driver
        self.pages = WhatsAppLoginPage()
        self.wait = WebDriverWait(self.driver, 20)

    def search_and_open_whatsapp(self):
        search = self.wait.until(EC.element_to_be_clickable(self.pages.SEARCH_BOX))
        search.send_keys("WhatsApp")
        search.submit()
        self.wait.until(EC.element_to_be_clickable(self.pages.WHATSAPP_SEARCH_RESULT)).click()

    def navigate_to_web_app(self):
        self.wait.until(EC.element_to_be_clickable(self.pages.LOGIN_TOP_NAV)).click()
        self.wait.until(lambda d: len(d.window_handles) > 1)
        self.driver.switch_to.window(self.driver.window_handles[1])

    def trigger_indonesia_error(self):
        # 1. Wait for the initial page load
        time.sleep(3) 
        
        # 2. Click 'Log in with phone number'
        link = self.wait.until(EC.presence_of_element_located(self.pages.LINK_WITH_PHONE_BUTTON))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", link)
        time.sleep(1)
        self.driver.execute_script("arguments[0].click();", link)
        print("Force-clicked the 'Log in with phone number' link.")

        # 3. Wait for the phone entry screen to animate in
        time.sleep(2) 

        # 4. Handle Country Selection
        # We use visibility instead of just clickable to ensure it's fully rendered
        dropdown = self.wait.until(EC.visibility_of_element_located(self.pages.COUNTRY_DROPDOWN))
        self.driver.execute_script("arguments[0].click();", dropdown)
        print("Opened Country Dropdown.")
        
        # 5. Select Indonesia
        # WhatsApp lists are dynamic; we wait for the option to be clickable
        indonesia = self.wait.until(EC.element_to_be_clickable(self.pages.INDONESIA_OPTION))
        self.driver.execute_script("arguments[0].click();", indonesia)
        print("Selected Indonesia.")
        
        # 6. Trigger the error by clicking Next without a number
        next_btn = self.wait.until(EC.element_to_be_clickable(self.pages.NEXT_BUTTON))
        next_btn.click()
