import time

from utils.apiBase import APIUtils
from playwright.sync_api import Playwright, expect

def test_e2e_WebApi(playwright : Playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    #Create Order and get Order ID
    #Using the object created in the apiBase.py
    api_utils = APIUtils()
    orderID = api_utils.createOrder(playwright)

    #Login to application
    page.goto("https://rahulshettyacademy.com/client/#/auth/login")
    page.get_by_placeholder("email@example.com").fill("skytest@test.com")
    page.locator('#userPassword').fill("Test@123")
    page.get_by_role('button').click()
    #SignOut Button
    # page.get_by_text(" Sign Out ").click()
    time.sleep(3)
    

    #Goto Orders page and confirm the order is present in the order history table
    page.get_by_text('ORDERS').click()
    #Dynamically find the order_id from the web table
    row = page.locator("tr").filter(has_text=orderID)
    row.get_by_role("button", name="View").click()
    expect(page.locator(".tagline")).to_contain_text("Thank you for Shopping With Us")
    time.sleep(3)

