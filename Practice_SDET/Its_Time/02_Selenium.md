# Selenium — Senior SDET Interview Q&A

## Questions
1. Selenium architecture (WebDriver W3C)?
2. findElement vs findElements?
3. Locator strategy & priority?
4. Implicit vs explicit vs fluent wait?
5. How to handle dynamic elements / stale element?
6. Frames, windows, alerts handling?
7. Actions class — when?
8. How to handle dropdowns?
9. Page Object Model & Page Factory?
10. How do you reduce flaky tests?
11. Headless & cross-browser?
12. Selenium Grid / parallel execution?
13. Handle file upload/download?
14. JavaScriptExecutor use cases?
15. Limitations of Selenium vs Playwright?

## Answers
**1. Architecture:** Test → Selenium client lib → W3C JSON over HTTP → browser driver → browser. W3C is now native, no JSON wire protocol needed.

**2. findElement vs findElements:** First returns single element (throws NoSuchElement if absent); second returns List (empty if none) — use for existence checks.

**3. Locators:** id > name > css selector > xpath. Prefer css over xpath (faster). Use stable attributes/data-testid; avoid brittle absolute xpaths.

**4. Waits:** Implicit = global poll for all finds. Explicit = WebDriverWait + ExpectedConditions for one condition. Fluent = explicit + custom polling + ignore exceptions. Never mix implicit+explicit. Use explicit.

**5. Stale/dynamic:** Re-find element after DOM change; wait for visibility/clickable; retry pattern; relative locators (4.x).

**6. Frames/windows/alerts:** `switchTo().frame()`, `switchTo().window(handle)`, `switchTo().alert().accept()`. Track window handles via getWindowHandles().

**7. Actions:** hover, drag-drop, right-click, key combos: `new Actions(driver).moveToElement(e).click().build().perform()`.

**8. Dropdowns:** `Select` for `<select>`; custom dropdowns = click + find option. 

**9. POM/PageFactory:** POM separates locators/actions per page; PageFactory uses `@FindBy` + initElements. Senior: prefer plain POM, lazy locators.

**10. Flaky reduction:** explicit waits, stable locators, isolated data, retry analyzer, no Thread.sleep, ThreadLocal driver, idempotent setup.

**11. Headless/cross-browser:** ChromeOptions `--headless=new`; run on Chrome/Firefox/Edge via options; matrix in CI.

**12. Grid:** Hub-node (now Grid 4 distributed) for parallel/remote; TestNG `parallel` + ThreadLocal driver.

**13. Files:** Upload via sendKeys path; download via browser prefs + verify on disk.

**14. JSExecutor:** scroll, click hidden el, set value, get text when normal fails — last resort.

**15. Limitations:** No auto-wait built-in, flaky, no network mock, slower. Playwright fixes these — mention you migrated suites and cut flakiness.
