"""Playwright reference solutions. Run: pytest test_saucedemo.py --headed
Install: pip install pytest-playwright && playwright install"""
import pytest
from playwright.sync_api import expect, Page


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
    def goto(self):
        self.page.goto("https://www.saucedemo.com")
    def login(self, user, pwd):
        self.page.fill("#user-name", user)
        self.page.fill("#password", pwd)
        self.page.click("#login-button")


class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
    def add_to_cart(self, name):
        slug = name.lower().replace(" ", "-")
        self.page.click(f"[data-test='add-to-cart-{slug}']")
    def cart_count(self):
        return self.page.locator(".shopping_cart_badge").inner_text()


@pytest.fixture
def logged_in(page: Page):
    lp = LoginPage(page); lp.goto(); lp.login("standard_user", "secret_sauce")
    return page


def test_login_success(logged_in):
    expect(logged_in).to_have_url("https://www.saucedemo.com/inventory.html")

def test_add_to_cart(logged_in):
    inv = InventoryPage(logged_in)
    inv.add_to_cart("Sauce Labs Backpack")
    expect(logged_in.locator(".shopping_cart_badge")).to_have_text("1")

@pytest.mark.parametrize("user,pwd,ok", [
    ("standard_user", "secret_sauce", True),
    ("locked_out_user", "secret_sauce", False),
    ("standard_user", "wrong", False),
])
def test_login_matrix(page, user, pwd, ok):
    lp = LoginPage(page); lp.goto(); lp.login(user, pwd)
    if ok:
        expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    else:
        expect(page.locator("[data-test='error']")).to_be_visible()
