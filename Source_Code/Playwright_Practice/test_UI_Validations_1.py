from playwright.sync_api import Page, expect

#Test to verify if 2 items(iphone & Nokia Edge) is showing in cart
def test_UIValidations(page : Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    page.get_by_label("Username:").fill("rahulshettyacademy")
    page.get_by_label("Password:").fill("Learning@830$3mK2")
    page.get_by_role("button", name="Sign In").click()
    product1 = page.locator("app-card").filter(has_text="iphone X")
    product1.get_by_role("button").click()
    product2 = page.locator("app-card").filter(has_text="Nokia Edge")
    product2.get_by_role("button").click()
    page.get_by_text(" Checkout").click()
    expect(page.locator(".media-body")).to_have_count(2)
    print(page.locator(".media-body").count())

def test_childWindowHandle(page : Page):
    page.goto("https://rahulshettyacademy.com/loginpagePractise/")
    #Python closure for handling child window
    with page.expect_popup() as newPage_info:
        page.get_by_role("link",name="Free Access to InterviewQues/ResumeAssistance/Material").click()   #new page
        childPage = newPage_info.value
        text = childPage.locator(".red").text_content()
        print(text)
        # Add null check before split
        if text is None:
            raise ValueError("Element with '.red' selector not found on child page")
        print(text)
        word = text.split("at")
        email_id = word[1].strip().split(" ")[0]
        assert email_id == "mentor@rahulshettyacademy.com"
