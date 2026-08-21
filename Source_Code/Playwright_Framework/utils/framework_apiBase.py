from playwright.sync_api import Playwright


orderpayload = {"orders": [{"country": "India","productOrderedId": "6960ea76c941646b7a8b3dd5"}]}

class APIUtils:

    #Get Token
    def getToken(self, playwright : Playwright, user_credentials):
        userName = user_credentials["userEmail"]
        userPassword = user_credentials["userPassword"]
        api_request_token = playwright.request.new_context(base_url="https://rahulshettyacademy.com")
        responseToken = api_request_token.post("/api/ecom/auth/login/", data={"userEmail" : userName, "userPassword" : userPassword})
        assert responseToken.ok
        print(responseToken)
        responseBody = responseToken.json()
        return responseBody["token"]

    #CreateOrder and fetch order JSON
    def createOrder(self, playwright : Playwright, user_credentials):
        loginToken = self.getToken(playwright, user_credentials)
        api_request_context = playwright.request.new_context(base_url="https://rahulshettyacademy.com/")
        response = api_request_context.post("/api/ecom/order/create-order", data=orderpayload,
        headers={"Authorization": loginToken, "Content-Type": "application/json" })
        print(response.json())
        responseBody = response.json()
        order_id = responseBody["orders"][0]
        return order_id