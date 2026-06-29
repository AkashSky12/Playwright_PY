# Playwright UI Automation — Theory (read once, 30 min)

Playwright = modern browser automation. Faster, more reliable than Selenium. Auto-waits for elements.

## Setup
```bash
pip install playwright pytest-playwright
playwright install
```

## 1. The two ways to run
- **Sync API + pytest** (use this — simplest for SDET): tests get a `page` fixture automatically.
- Standalone scripts (for learning only).

## 2. First test
```python
def test_title(page):
    page.goto("https://playwright.dev")
    assert "Playwright" in page.title()
```
Run: `pytest --headed` (watch browser) or `pytest` (headless).

## 3. Locators (THE core skill) — prefer these top to bottom
```python
page.get_by_role("button", name="Submit")   # best, accessible
page.get_by_text("Login")
page.get_by_label("Email")
page.get_by_placeholder("Search")
page.get_by_test_id("submit")                # data-testid
page.locator("#id");  page.locator(".class") # CSS fallback
```

## 4. Actions
```python
page.click("text=Login")
page.fill("#email", "a@b.com")
page.type("#search", "shoes")
page.check("#agree");  page.select_option("#country", "US")
page.press("#search", "Enter")
```

## 5. Assertions (auto-wait, no sleeps!)
```python
from playwright.sync_api import expect
expect(page.get_by_role("heading")).to_be_visible()
expect(page).to_have_title("Home")
expect(page.locator("#cart")).to_have_text("3 items")
```

## 6. Waiting — you almost never sleep. It auto-waits. If needed:
```python
page.wait_for_selector("#result")
page.wait_for_url("**/dashboard")
```

## 7. Page Object Model (interviews love this)
```python
class LoginPage:
    def __init__(self, page): self.page = page
    def login(self, u, p):
        self.page.fill("#user", u)
        self.page.fill("#pass", p)
        self.page.click("button[type=submit]")
```

## 8. Screenshots & trace
```python
page.screenshot(path="shot.png")
# pytest --tracing=on  then: playwright show-trace trace.zip
```

## IGNORE: visual regression, network mocking deep dive, mobile emulation, multi-tab edge cases.

➡️ Now do `02_exercises.md`.
