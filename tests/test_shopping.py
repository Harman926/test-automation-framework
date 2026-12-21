from pages.login_page import LoginPage
from pages.shop_pages import CartPage, CheckoutPage, InventoryPage


def test_checkout(driver):
    login = LoginPage(driver)
    login.open()
    login.login("standard_user", "secret_sauce")

    inventory = InventoryPage(driver)
    inventory.add_backpack()
    assert inventory.cart_count() == "1"
    inventory.open_cart()

    cart = CartPage(driver)
    assert cart.item_name() == "Sauce Labs Backpack"
    cart.checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_details("Test", "User", "160012")
    checkout.finish()
    assert checkout.message() == "Thank you for your order!"