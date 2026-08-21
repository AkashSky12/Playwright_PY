from pageObjects.orderDetailPage import OrderDetailPage

class OrderHistoryPage:
    
    def __init__(self, page):
        self.page = page
        
    def selectOrder(self, orderID):
        row = self.page.locator("tr").filter(has_text=orderID)
        row.get_by_role("button", name="View").click()
        orderDetailPage = OrderDetailPage(self.page)
        return orderDetailPage
        