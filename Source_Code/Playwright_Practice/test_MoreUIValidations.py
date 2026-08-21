import time

from playwright.sync_api import Page, expect

def test_UIChecks(page : Page):
    page.goto("https://rahulshettyacademy.com/AutomationPractice/")
    #To verify the textbox placeholder is visible or no
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_visible()
    page.get_by_role("button", name="Hide").click()
    expect(page.get_by_placeholder("Hide/Show Example")).to_be_hidden()

    #To handle alert boxes
    page.on("dialog", lambda dialog: dialog.accept())
    page.locator("#confirmbtn").click()

    #To handle iframes
    pageFrame = page.frame_locator("#courses-iframe")
    pageFrame.get_by_role("link", name="All Access plan").click()
    #Validate specific text in the webpage
    expect(pageFrame.locator("body")).to_contain_text("Happy Subscibers!")

    #To perform mouse hover
    page.locator("#mousehover").hover()
    page.get_by_role("link", name="Top").click()

    #To handle web tables
    #Validate the price of rice is equal to 37
    page.goto("https://rahulshettyacademy.com/seleniumPractise/#/offers")
    for index in range(page.locator("th").count()):
        if page.locator("th").nth(index).filter(has_text="Price").count()>0:
            priceColValue = index
            print("Price column value is: ", index)
            break
    riceRow = page.locator("tr").filter(has_text="Rice")
    expect(riceRow.page.locator("td").nth(priceColValue)).to_have_text("37")
    