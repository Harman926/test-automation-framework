import os
import allure
import pytest
from selenium import webdriver
from api.booking_client import BookingClient

@pytest.fixture
def client():
    api = BookingClient()
    api.authenticate()
    return api


@pytest.fixture
def payload():
    return {
        "firstname": "Test",
        "lastname": "User",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-15"},
        "additionalneeds": "Breakfast",
    }


@pytest.fixture
def booking_id(client, payload):
    new_id = client.create(payload).json()["bookingid"]
    yield new_id
    client.delete(new_id)  # test ke baad safai

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    if os.getenv("CI"):  # GitHub par screen nahi hoti
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1400,1000")
    # Chrome ke password popups band
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    driver = item.funcargs.get("driver")
    if driver and report.when == "call" and report.failed:
        allure.attach(driver.get_screenshot_as_png(), "screenshot",
                      allure.attachment_type.PNG)