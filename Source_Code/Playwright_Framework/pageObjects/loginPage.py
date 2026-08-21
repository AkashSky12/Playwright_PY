from pageObjects.dashboardPage import DashboardPage


class LoginPage:

    def __init__(self, page):
        self.page = page


    def navigate(self):
        self.page.goto("https://rahulshettyacademy.com/client/#/auth/login")

    def login(self, userName, userPassword):
        self.page.get_by_placeholder("email@example.com").fill(userName)
        self.page.locator('#userPassword').fill(userPassword)
        self.page.get_by_role('button').click()
        dashBoardPage = DashboardPage(self.page)
        return dashBoardPage