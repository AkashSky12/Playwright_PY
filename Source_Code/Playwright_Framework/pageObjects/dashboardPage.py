import time
from pageObjects.orderHistoryPage import OrderHistoryPage

class DashboardPage:
    
    def __init__(self, page):
            self.page = page
    
    def selectOrderNavLink(self):
        self.page.get_by_text('ORDERS').wait_for(state="visible", timeout=6000)
        self.page.get_by_text('ORDERS').click()
        orderHistoryPage = OrderHistoryPage(self.page)
        return orderHistoryPage