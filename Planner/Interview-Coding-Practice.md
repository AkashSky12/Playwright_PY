# Live Coding Practice — Playwright, Selenium, API & SQL

Companion to [Interview-Prep-Plan.md](Interview-Prep-Plan.md). Hands-on exercises for the coding rounds, each with a **task**, a **hint**, and a **model solution**. Cover the solution, attempt first, then compare.

**Recommended practice sites (safe, public):**
- UI: `https://playwright.dev/`, `https://the-internet.herokuapp.com/`, `https://www.saucedemo.com/`
- API: `https://reqres.in/`, `https://jsonplaceholder.typicode.com/`
- SQL: `https://sqlbolt.com/`, LeetCode "Top SQL 50"

**Local setup (one-time):**
```bash
# Playwright (Python)
python -m venv .venv && source .venv/bin/activate
pip install pytest playwright pytest-playwright
playwright install
# run: pytest -q

# Selenium (Java) — Maven deps: selenium-java, testng, webdrivermanager
```

---

## Part 1 — Playwright (Python)

### PW-1. Basic navigation + assertion
**Task:** Open the Playwright homepage and assert the title contains "Playwright".
**Hint:** Use `expect(page).to_have_title(...)` with a regex.
<details><summary>Solution</summary>

```python
import re
from playwright.sync_api import Page, expect

def test_homepage_title(page: Page):
    page.goto("https://playwright.dev/")
    expect(page).to_have_title(re.compile("Playwright"))
```
</details>

### PW-2. Click + navigation
**Task:** From the homepage, click "Get started" and assert the URL contains `/docs/intro`.
<details><summary>Solution</summary>

```python
from playwright.sync_api import Page, expect

def test_get_started(page: Page):
    page.goto("https://playwright.dev/")
    page.get_by_role("link", name="Get started").click()
    expect(page).to_have_url(re.compile(r".*/docs/intro"))
    expect(page.get_by_role("heading", name="Installation")).to_be_visible()
```
</details>

### PW-3. Login form (data-driven)
**Task:** On `https://www.saucedemo.com/`, log in with `standard_user` / `secret_sauce` and assert the inventory page loads. Parametrize with a locked-out user expecting an error.
<details><summary>Solution</summary>

```python
import pytest
from playwright.sync_api import Page, expect

@pytest.mark.parametrize("user,pwd,expect_success", [
    ("standard_user", "secret_sauce", True),
    ("locked_out_user", "secret_sauce", False),
])
def test_login(page: Page, user, pwd, expect_success):
    page.goto("https://www.saucedemo.com/")
    page.get_by_placeholder("Username").fill(user)
    page.get_by_placeholder("Password").fill(pwd)
    page.get_by_role("button", name="Login").click()
    if expect_success:
        expect(page).to_have_url(re.compile(r".*inventory.html"))
    else:
        expect(page.locator("[data-test='error']")).to_contain_text("locked out")
```
</details>

### PW-4. Handle a dynamic table
**Task:** Read all rows from a product/inventory list and assert an item exists with a given name.
**Hint:** Locate repeated elements and iterate with `.all()` or `.all_text_contents()`.
<details><summary>Solution</summary>

```python
def test_inventory_contains(page: Page):
    # assume logged in
    names = page.locator(".inventory_item_name").all_text_contents()
    assert "Sauce Labs Backpack" in names
    assert len(names) == 6
```
</details>

### PW-5. Network mocking
**Task:** Intercept an API call and return a fake response, then assert the UI renders it.
<details><summary>Solution</summary>

```python
def test_mock_api(page: Page):
    def handle(route):
        route.fulfill(status=200, json={"items": [{"name": "Mock Pizza"}]})
    page.route("**/api/products", handle)
    page.goto("https://example.com/products")
    expect(page.get_by_text("Mock Pizza")).to_be_visible()
```
</details>

### PW-6. API request via Playwright
**Task:** Use the `request` fixture to POST to reqres.in and validate the response.
<details><summary>Solution</summary>

```python
def test_api_create(playwright):
    ctx = playwright.request.new_context(base_url="https://reqres.in")
    resp = ctx.post("/api/users", data={"name": "akash", "job": "qa-lead"})
    assert resp.status == 201
    body = resp.json()
    assert body["name"] == "akash"
    assert "id" in body
    ctx.dispose()
```
</details>

### PW-7. Accessibility scan with axe
**Task:** Run an axe-core scan on a page and assert there are no violations.
**Hint:** `pip install axe-playwright-python`.
<details><summary>Solution</summary>

```python
from axe_playwright_python.sync_playwright import Axe

def test_accessibility(page: Page):
    page.goto("https://playwright.dev/")
    results = Axe().run(page)
    assert results.violations_count == 0, results.generate_report()
```
</details>

---

## Part 2 — Selenium (Java) + TestNG

### SE-1. Setup + basic test
**Task:** Open a page and assert the title.
<details><summary>Solution</summary>

```java
import io.github.bonigarcia.wdm.WebDriverManager;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import org.testng.Assert;
import org.testng.annotations.*;

public class TitleTest {
    WebDriver driver;

    @BeforeMethod public void setUp() {
        WebDriverManager.chromedriver().setup();
        driver = new ChromeDriver();
    }

    @Test public void titleTest() {
        driver.get("https://the-internet.herokuapp.com/");
        Assert.assertTrue(driver.getTitle().contains("The Internet"));
    }

    @AfterMethod public void tearDown() { driver.quit(); }
}
```
</details>

### SE-2. Explicit wait
**Task:** Click a button that reveals a message after a delay; wait for it.
<details><summary>Solution</summary>

```java
import org.openqa.selenium.*;
import org.openqa.selenium.support.ui.*;
import java.time.Duration;

@Test public void dynamicLoading() {
    driver.get("https://the-internet.herokuapp.com/dynamic_loading/1");
    driver.findElement(By.cssSelector("#start button")).click();
    WebDriverWait wait = new WebDriverWait(driver, Duration.ofSeconds(10));
    WebElement finish = wait.until(
        ExpectedConditions.visibilityOfElementLocated(By.id("finish")));
    Assert.assertEquals(finish.getText(), "Hello World!");
}
```
</details>

### SE-3. Page Object Model
**Task:** Model a login page and write a test using it.
<details><summary>Solution</summary>

```java
// LoginPage.java
public class LoginPage {
    private final WebDriver driver;
    private final By username = By.id("username");
    private final By password = By.id("password");
    private final By submit   = By.cssSelector("button[type='submit']");

    public LoginPage(WebDriver driver) { this.driver = driver; }

    public void login(String u, String p) {
        driver.findElement(username).sendKeys(u);
        driver.findElement(password).sendKeys(p);
        driver.findElement(submit).click();
    }
}

// LoginTest.java
@Test public void validLogin() {
    driver.get("https://the-internet.herokuapp.com/login");
    new LoginPage(driver).login("tomsmith", "SuperSecretPassword!");
    Assert.assertTrue(driver.findElement(By.cssSelector(".flash.success"))
                            .getText().contains("You logged into"));
}
```
</details>

### SE-4. Data-driven with DataProvider
<details><summary>Solution</summary>

```java
@DataProvider(name = "creds")
public Object[][] creds() {
    return new Object[][] {
        {"tomsmith", "SuperSecretPassword!", true},
        {"bad", "wrong", false}
    };
}

@Test(dataProvider = "creds")
public void login(String u, String p, boolean success) {
    driver.get("https://the-internet.herokuapp.com/login");
    new LoginPage(driver).login(u, p);
    String flash = driver.findElement(By.id("flash")).getText();
    Assert.assertEquals(flash.contains("You logged into"), success);
}
```
</details>

### SE-5. Handle dropdown, alert, frames
<details><summary>Solution</summary>

```java
// Dropdown
new Select(driver.findElement(By.id("dropdown"))).selectByVisibleText("Option 1");

// Alert
driver.switchTo().alert().accept();

// iFrame
driver.switchTo().frame("mce_0_ifr");
// ... interact ...
driver.switchTo().defaultContent();
```
</details>

---

## Part 3 — API Testing (REST Assured, Java)

### API-1. GET + validate
<details><summary>Solution</summary>

```java
import static io.restassured.RestAssured.*;
import static org.hamcrest.Matchers.*;

@Test public void getUser() {
    given()
      .baseUri("https://reqres.in")
    .when()
      .get("/api/users/2")
    .then()
      .statusCode(200)
      .body("data.id", equalTo(2))
      .body("data.email", containsString("@"));
}
```
</details>

### API-2. POST + extract value
<details><summary>Solution</summary>

```java
@Test public void createUser() {
    String id =
    given()
      .baseUri("https://reqres.in")
      .contentType("application/json")
      .body("{\"name\":\"akash\",\"job\":\"qa\"}")
    .when()
      .post("/api/users")
    .then()
      .statusCode(201)
      .body("name", equalTo("akash"))
      .extract().path("id");
    Assert.assertNotNull(id);
}
```
</details>

### API-3. Schema validation
**Hint:** add `rest-assured-json-schema-validator`, place `schema.json` in resources.
<details><summary>Solution</summary>

```java
import static io.restassured.module.jsv.JsonSchemaValidator.matchesJsonSchemaInClasspath;

@Test public void schema() {
    given().baseUri("https://reqres.in")
    .when().get("/api/users/2")
    .then().assertThat().body(matchesJsonSchemaInClasspath("user-schema.json"));
}
```
</details>

---

## Part 4 — SQL Exercises

Assume tables:
```
customers(id, name, city, created_at)
orders(id, customer_id, amount, status, created_at)
products(id, name, price, category)
```

### SQL-1. Total spend per customer (only those who ordered)
<details><summary>Solution</summary>

```sql
SELECT c.name, SUM(o.amount) AS total_spend
FROM customers c
JOIN orders o ON o.customer_id = c.id
GROUP BY c.name
ORDER BY total_spend DESC;
```
</details>

### SQL-2. Customers with NO orders (LEFT JOIN + NULL check)
<details><summary>Solution</summary>

```sql
SELECT c.id, c.name
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.id
WHERE o.id IS NULL;
```
</details>

### SQL-3. Find duplicate customer names
<details><summary>Solution</summary>

```sql
SELECT name, COUNT(*) AS cnt
FROM customers
GROUP BY name
HAVING COUNT(*) > 1;
```
</details>

### SQL-4. Second highest order amount
<details><summary>Solution</summary>

```sql
-- Approach 1: subquery
SELECT MAX(amount) AS second_highest
FROM orders
WHERE amount < (SELECT MAX(amount) FROM orders);

-- Approach 2: window function
SELECT DISTINCT amount
FROM (
  SELECT amount, DENSE_RANK() OVER (ORDER BY amount DESC) AS rnk
  FROM orders
) t
WHERE rnk = 2;
```
</details>

### SQL-5. Top-selling category (join + group + order + limit)
<details><summary>Solution</summary>

```sql
SELECT p.category, SUM(o.amount) AS revenue
FROM orders o
JOIN products p ON p.id = o.product_id
GROUP BY p.category
ORDER BY revenue DESC
LIMIT 1;
```
</details>

### SQL-6. Orders in the last 7 days by status
<details><summary>Solution</summary>

```sql
SELECT status, COUNT(*) AS cnt
FROM orders
WHERE created_at >= NOW() - INTERVAL '7 days'   -- PostgreSQL
-- MySQL: WHERE created_at >= NOW() - INTERVAL 7 DAY
GROUP BY status;
```
</details>

### SQL-7. Data-validation query (QA scenario)
**Task:** After a UI creates an order for customer 42, verify exactly one pending order exists.
<details><summary>Solution</summary>

```sql
SELECT COUNT(*) AS pending_orders
FROM orders
WHERE customer_id = 42 AND status = 'pending';
-- Assert result = 1 in your test
```
</details>

---

## Part 5 — Whiteboard / Verbal Coding Prompts

Practice explaining these out loud (no IDE):
1. Design a POM-based framework for a multi-language e-commerce site (structure, config, data, reporting).
2. How would you make a flaky login test reliable? (walk through causes → fixes)
3. Given an API and a DB, design an end-to-end test that validates both layers.
4. How would you parallelise 2,000 UI tests and keep runtime under 15 minutes?
5. Design a CI workflow (YAML pseudocode) that runs functional + accessibility tests on every PR with a quality gate.

<details><summary>Framework for prompt #5</summary>

```yaml
name: qa
on: [pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    strategy:
      matrix: { browser: [chromium, firefox, webkit] }
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: '3.12' }
      - run: pip install -r requirements.txt && playwright install --with-deps
      - run: pytest --browser ${{ matrix.browser }} --tracing=retain-on-failure
      - uses: actions/upload-artifact@v4
        if: failure()
        with: { name: traces-${{ matrix.browser }}, path: test-results/ }
    # A failing job blocks the PR merge = quality gate
```
</details>

---

*Drill order: do 2 Playwright + 1 Selenium + 2 SQL per session. Time yourself — aim to solve each in under 10 minutes and explain your reasoning aloud.*
