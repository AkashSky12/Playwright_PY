"""Appium reference (Android calculator). Run after: appium server up + emulator.
pip install Appium-Python-Client pytest"""
import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    opts = UiAutomator2Options()
    opts.platform_name = "Android"
    opts.device_name = "emulator-5554"
    opts.app_package = "com.google.android.calculator"
    opts.app_activity = "com.android.calculator2.Calculator"
    d = webdriver.Remote("http://localhost:4723", options=opts)
    yield d
    d.quit()


class CalculatorScreen:
    def __init__(self, driver):
        self.driver = driver
    def tap(self, acc_id):
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, acc_id))).click()
    def add(self, a, b):
        self.tap(str(a)); self.tap("plus"); self.tap(str(b)); self.tap("equals")
        return self.driver.find_element(AppiumBy.ID, "com.google.android.calculator:id/result_final").text


def test_addition(driver):
    calc = CalculatorScreen(driver)
    assert calc.add(7, 3) == "10"

@pytest.mark.parametrize("a,b,exp", [(1,2,"3"),(5,5,"10"),(9,0,"9")])
def test_sums(driver, a, b, exp):
    assert CalculatorScreen(driver).add(a, b) == exp
