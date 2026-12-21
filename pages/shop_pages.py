from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class InventoryPage(BasePage):
    ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")
    BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART = (By.CLASS_NAME, "shopping_cart_link")

    def add_backpack(self):
        self.click(self.ADD_BACKPACK)

    def cart_count(self):
        return self.find(self.BADGE).text

    def open_cart(self):
        self.click(self.CART)


class CartPage(BasePage):
    ITEM = (By.CLASS_NAME, "inventory_item_name")
    CHECKOUT = (By.ID, "checkout")

    def item_name(self):
        return self.find(self.ITEM).text

    def checkout(self):
        self.click(self.CHECKOUT)


class CheckoutPage(BasePage):
    FIRST = (By.ID, "first-name")
    LAST = (By.ID, "last-name")
    ZIP = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    FINISH = (By.ID, "finish")
    DONE = (By.CLASS_NAME, "complete-header")

    def fill_details(self, first, last, postcode):
        self.type(self.FIRST, first)
        self.type(self.LAST, last)
        self.type(self.ZIP, postcode)
        self.click(self.CONTINUE)

    def finish(self):
        self.click(self.FINISH)

    def message(self):
        return self.find(self.DONE).text