from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class AccountMenu:
    TOGGLE = (By.ID, "profileDropdown")
    LOGOUT_LINK = (By.CSS_SELECTOR, 'a[href="/logout"]')

    def __init__(self, browser):
        self.wait = WebDriverWait(browser, timeout=5)

    def open(self):
        self.wait.until(EC.element_to_be_clickable(self.TOGGLE)).click()

    def get_logout_text(self):
        link = self.wait.until(EC.visibility_of_element_located(self.LOGOUT_LINK))
        return link.text.strip()
