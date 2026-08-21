import time
from playwright.sync_api import Page, Playwright, expect

fakePayloadOrderResponse = {"data": [], "message": "No Orders"}

#API response mocking
#api_call to browser: api_call contact server and returns back response, then browser uses the response to generate html/data on the page
#The response got back from server can be tweaked using the "fulfill" method
def intercept_response(route):
    route.fulfill(
        json = fakePayloadOrderResponse
    )   

#When there are zero orders in Orders page, verify the no orders message is displayed
def test_network_1(page : Page):
    page.goto("https://rahulshettyacademy.com/client/#/auth/login")
    page.route("https://rahulshettyacademy.com/api/ecom/order/get-orders-for-customer/*", intercept_response)
    page.get_by_placeholder("email@example.com").fill("skytest@test.com")
    page.locator('#userPassword').fill("Test@123")
    page.get_by_role('button').click()
    time.sleep(3)
    page.get_by_text('ORDERS').click()
    order_test = page.locator(".mt-4").text_content()
    print(order_test)
