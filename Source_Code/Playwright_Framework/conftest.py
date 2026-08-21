import time
import pytest

#Default browser selection
def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome", help="Browser Selection"
    )
    #Default url selection
    parser.addoption(
        "--url_name", action="store", default="https://rahulshettyacademy.com/client/", help="Browser Selection"
    )

@pytest.fixture(scope="session")
def user_cred(request):
    return request.param

@pytest.fixture
def browserInstance(
    playwright, request
):  # This is fixture in conf, we can avoid Playwright import, if needed we can use
    browser_name = request.config.getoption("browser_name")
    url_name = request.config.getoption("url_name")
    if browser_name=="chrome":
        browser = playwright.chromium.launch(headless=False)
    elif browser_name=="firefox":
        browser = playwright.firefox.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    #page.goto(url_name)
    yield page
    time.sleep(3)  # just for checking purpose, can be removed later
    context.close()
    browser.close()
