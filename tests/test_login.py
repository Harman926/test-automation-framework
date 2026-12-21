from pages.login_page import LoginPage


def test_valid_login(driver):
    page = LoginPage(driver)
    page.open()
    page.login("standard_user", "secret_sauce")
    page.wait.until(lambda d: "inventory" in d.current_url)


def test_locked_user(driver):
    page = LoginPage(driver)
    page.open()
    page.login("locked_out_user", "secret_sauce")
    assert "locked out" in page.error_message()