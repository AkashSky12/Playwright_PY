import time
from utils.apiBase import APIUtils
from playwright.sync_api import Playwright, Page, expect

#API request mocking, before hitting the server
def intercept_request(route):
    route.continue_(url="https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=1230ea76c941646b7a8b3dd5")

#Create a new order from a new ID and add the id here this will work
def test_network_2(page : Page):
    page.goto("https://rahulshettyacademy.com/client/#/auth/login")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-details?id=*", intercept_request)
    page.get_by_placeholder("email@example.com").fill("skytest@test.com")
    page.locator('#userPassword').fill("Test@123")
    page.get_by_role('button').click()
    time.sleep(3)
    page.get_by_text('ORDERS').click()
    page.get_by_text('View').first.click()
    message = page.locator(".blink_me").text_content()
    print(message)

#Bypassing logging in the application browser, by placing the key/value of the token in the local storage of browser and accessing the website
def test_session_storage(playwright : Playwright):
    api_utils = APIUtils()
    getToken = api_utils.getToken(playwright)
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    #Script to inject token in session local storage
    page.add_init_script(f"""localStorage.setItem('token', '{getToken}')""")
    page.goto("https://rahulshettyacademy.com/client/")
    page.get_by_text('ORDERS').click()
    expect(page.get_by_text("Your Orders")).to_be_visible()


