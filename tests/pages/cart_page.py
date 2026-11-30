from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException


class CartPage:
    """Page Object for interacting with the shopping cart page (/cart)."""

    ROW_ITEMS = (By.CSS_SELECTOR, ".card-body > .row")
    QUANTITY = (By.XPATH, ".//span[@id='quantity']")
    TOTAL_AMOUNT = (By.ID, "totalamount")
    SUBTOTAL_AMOUNT = (By.ID, "amount_tt")
    EMPTY_CART_MESSAGE = (By.XPATH, "//h1[contains(text(), 'Your Cart is Empty')]")
    NAVIGATION_CART_LINK = (By.CSS_SELECTOR, '#items a[href="/cart"]')
    NAVIGATION_CART_ICON = (By.CSS_SELECTOR, "i, svg")

    def __init__(self, browser, live_server):
        self.browser = browser
        self.live_server = live_server
        self.wait = WebDriverWait(browser, timeout=5)

    def open(self):
        """Navigate to /cart and wait for page to render."""
        self.browser.get(f"{self.live_server}/cart")
        return self

    def get_row(self, product_name):
        """Locate candidate rows with .card-body > .row and select the one matching product_name."""
        rows = self.wait.until(EC.presence_of_all_elements_located(self.ROW_ITEMS))
        for row in rows:
            try:
                title = row.find_element(By.TAG_NAME, "h3").text.strip()
                if title == product_name:
                    return row
            except NoSuchElementException:
                continue
        raise NoSuchElementException(f"Cart row for product '{product_name}' not found.")

    def get_quantity(self, product_name):
        """Return the visible quantity string from the product's scoped row."""
        row = self.get_row(product_name)
        qty_elem = row.find_element(*self.QUANTITY)
        return qty_elem.text.strip()

    def click_plus(self, product_name):
        """Click plus and wait for the displayed quantity to change."""
        self._click_quantity_control(product_name, ".plus-cart")

    def click_minus(self, product_name):
        """Click minus and wait for the displayed quantity to change."""
        self._click_quantity_control(product_name, ".minus-cart")

    def _click_quantity_control(self, product_name, control):
        row = self.get_row(product_name)
        quantity = row.find_element(*self.QUANTITY)
        previous_quantity = quantity.text.strip()
        row.find_element(By.CSS_SELECTOR, control).click()
        self.wait.until(lambda _: quantity.text.strip() != previous_quantity)

    def click_remove(self, product_name):
        """Click Remove and wait for the original cart row to detach."""
        row = self.get_row(product_name)
        remove_btn = row.find_element(By.CSS_SELECTOR, ".remove-cart")
        remove_btn.click()
        self.wait.until(EC.staleness_of(row))

    def get_total(self):
        """Return the visible total amount string from the cart summary."""
        total_elem = self.wait.until(EC.visibility_of_element_located(self.TOTAL_AMOUNT))
        return total_elem.text.strip()

    def get_subtotal(self):
        """Return the visible subtotal amount string from the cart summary."""
        subtotal_elem = self.wait.until(EC.visibility_of_element_located(self.SUBTOTAL_AMOUNT))
        return subtotal_elem.text.strip()

    def get_empty_cart_text(self):
        """Return the visible empty cart heading text."""
        elem = self.wait.until(EC.visibility_of_element_located(self.EMPTY_CART_MESSAGE))
        return elem.text.strip()

    def get_navigation_cart_icon_classes(self):
        """Read the classes that select the icon in the visible navigation link."""
        link = self.wait.until(EC.visibility_of_element_located(self.NAVIGATION_CART_LINK))
        icon = link.find_element(*self.NAVIGATION_CART_ICON)
        return icon.get_dom_attribute("class").split()
