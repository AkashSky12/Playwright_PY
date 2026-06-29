# Automation Framework — Appium + API (Senior SDET)

## Questions
1. Appium framework design?
2. Capabilities management?
3. POM/screen objects mobile?
4. Driver lifecycle & parallel?
5. Android+iOS shared code?
6. Cloud device integration?
7. Waits & gestures utils?
8. API framework structure?
9. Reusable API clients?
10. Auth/token fixtures?
11. Combine mobile + API?
12. Reporting?
13. Test data mgmt?
14. CI for mobile?
15. Common challenges?

## Answers
**1. Appium design:** tests/, screens/, base driver factory, capabilities config, utils, reports; pytest/TestNG.

**2. Caps:** per-platform JSON/properties; UiAutomator2/XCUITest; cloud vs local toggle.

**3. Screen objects:** classes wrap mobile locators (accessibility id) + actions.

**4. Driver:** fixture create/quit per test; parallel via ports+udid/cloud.

**5. Shared code:** common interface, platform-specific locators, single test logic.

**6. Cloud:** BrowserStack/Sauce caps to remote URL for device matrix.

**7. Utils:** explicit waits, swipe/scroll helpers, permission accept.

**8. API structure:** clients/ wrappers, tests/, schema/, conftest, env config.

**9. Clients:** reusable methods (login, create) returning typed responses.

**10. Auth:** token fixture shared, refresh.

**11. Mobile+API:** API seeds data fast, mobile verifies UI.

**12. Reporting:** Allure; logs, screenshots.

**13. Data:** isolated, seeded via API, cleaned up.

**14. CI:** emulators/cloud, parallel, artifacts.

**15. Challenges:** device variance, timing, popups, slow — stable ids + waits + cloud.
