import time
from playwright.sync_api import Page, expect
from playwright.sync_api import Playwright

def test_playwrightBasics(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://rahulshettyacademy.com")

def test_playwrightShortcut(page : Page):
    page.goto("https://rahulshettyacademy.com")

def test_locators(page : Page):
     page.goto("https://rahulshettyacademy.com/loginpagePractise/")
     page.get_by_label("Username:").fill("rahulshettyacademy")
     page.get_by_label("Password:").fill("Learning@830$3mK22")
     page.get_by_role("combobox").select_option("teach")
     page.locator("#terms").check()
     page.get_by_role("link", name="terms and conditions").click()
    #  time.sleep(3)
     page.get_by_role("button", name="Sign In").click()
     #Incorrect username/password. - performing assertion
     expect(page.get_by_text("Incorrect username/password.")).to_be_visible()
     time.sleep(7)

def test_firefox(playwright : Playwright):
    firefoxBrowser = playwright.firefox.launch(headless=False)
    page = firefoxBrowser.new_page()
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK22")
    page.get_by_role("combobox").select_option("teach")
    page.locator("#terms").check()
    page.get_by_role("link", name="terms and conditions").click()
    #  time.sleep(3)
    page.get_by_role("button", name="Sign In").click()
    #Incorrect username/password. - performing assertion
    expect(page.get_by_text("Incorrect username/password.")).to_be_visible()
    time.sleep(7)