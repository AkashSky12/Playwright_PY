# Selenium — Advanced/Scenario Q&A (Part 2)

## Questions
1. Stale element — full strategy?
2. Click intercepted error fix?
3. Shadow DOM handling?
4. Multiple tabs/windows switching?
5. Robust dynamic table read?
6. Wait for AJAX/spinner?
7. Cookies/session handling?
8. Browser zoom/resolution issues?
9. CAPTCHA/2FA testing approach?
10. Screenshots of element only?
11. Relative locators (4.x)?
12. Cross-browser flakiness cause?
13. Slow tests — speed up?
14. Custom ExpectedCondition?
15. Selenium Manager (driver mgmt)?

## Answers
**1.** Re-find after DOM change, wait visible/clickable, retry, page object lazy locators.
**2.** Scroll into view, wait clickable, close overlays, JS click last.
**3.** `getShadowRoot()` then find inside; or JS executor.
**4.** getWindowHandles, switchTo().window(handle), close+return.
**5.** Loop rows/cols by index/header, build map, assert.
**6.** Wait for spinner invisible / element present, not sleep.
**7.** manage().getCookies(), add cookie to skip login.
**8.** set window size; consistent viewport in CI.
**9.** mock/bypass in test env, stub OTP, don't automate real CAPTCHA.
**10.** element.getScreenshotAs(file).
**11.** above/below/near for layout-based finds.
**12.** timing/render diffs; use waits + stable locators.
**13.** parallel, headless, API setup, reduce sleeps.
**14.** implement Function<WebDriver,Boolean> for custom wait.
**15.** auto-downloads matching driver, no manual paths.
