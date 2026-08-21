import json
import time
from pageObjects.loginPage import LoginPage
import pytest

from utils.framework_apiBase import APIUtils
from playwright.sync_api import Playwright, expect

#To convert JSON file to Python object use the below syntax:
with open("data/credentials.json") as f:
    test_data = json.load(f)
    print(test_data)
    user_cred_list = test_data["user_credentials"]

@pytest.mark.parametrize("user_cred", user_cred_list)
def test_e2e_WebApi(playwright : Playwright, user_cred, browserInstance):
    userName = user_cred["userEmail"]
    userPassword = user_cred["userPassword"]
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    #Create Order and get Order ID
    #Using the object created in the apiBase.py
    api_utils = APIUtils()
    orderID = api_utils.createOrder(playwright, user_cred)

    #Login to application
    loginPage = LoginPage(browserInstance)
    loginPage.navigate()
    dashboardPage = loginPage.login(userName, userPassword)
    
    #SignOut Button
    # page.get_by_text(" Sign Out ").click()
    # time.sleep(3)
    
    #Goto Orders page and confirm the order is present in the order history table
    orderHistoryPage = dashboardPage.selectOrderNavLink()
    
    #Dynamically find the order_id from the web table
    orderDetailPage = orderHistoryPage.selectOrder(orderID)
    orderDetailPage.validateOrderMessage()
    time.sleep(3)

