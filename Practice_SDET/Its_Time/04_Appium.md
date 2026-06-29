# Appium — Senior SDET Interview Q&A

## Questions
1. Appium architecture?
2. Desired/W3C capabilities — key ones?
3. UiAutomator2 vs Espresso vs XCUITest?
4. Locator strategies on mobile?
5. Native vs hybrid vs web app testing?
6. Gestures: tap, swipe, scroll, drag?
7. How to handle permissions/popups?
8. Real device vs emulator/simulator?
9. Parallel mobile execution?
10. Handling waits on mobile?
11. App reset strategies (noReset/fullReset)?
12. How to inspect elements (Appium Inspector)?
13. Cloud device farms (BrowserStack/SauceLabs)?
14. Common flakiness causes on mobile?
15. Appium 2.0 changes?

## Answers
**1. Architecture:** Client (Python/Java) -> Appium server (Node) -> platform driver (UiAutomator2/XCUITest) -> device. W3C protocol, same as WebDriver.

**2. Capabilities:** platformName, deviceName, app/appPackage+appActivity, automationName, udid, noReset/fullReset, newCommandTimeout.

**3. Drivers:** UiAutomator2 = Android default; Espresso = faster, white-box Android; XCUITest = iOS. Choose UiAutomator2 unless deep instrumentation needed.

**4. Locators:** accessibility id (best, cross-platform), id (resource-id), -android uiautomator / -ios predicate, xpath (slowest, last resort).

**5. App types:** native = platform widgets; web = mobile browser; hybrid = webview, switch context NATIVE_APP <-> WEBVIEW.

**6. Gestures:** W3C Actions / driver.swipe, tap, scroll into view via uiautomator; pinch/zoom via pointer actions.

**7. Permissions:** autoGrantPermissions cap; or accept system dialogs; appium:autoAcceptAlerts iOS.

**8. Real vs emu:** emulator fast/cheap for dev; real device for performance, sensors, network; cloud for matrix.

**9. Parallel:** multiple Appium servers/ports + unique udid; cloud grids; isolate sessions.

**10. Waits:** explicit WebDriverWait; avoid sleeps; wait for element + condition.

**11. Reset:** noReset keeps data, fullReset wipes/reinstall. Balance speed vs clean state.

**12. Inspector:** Appium Inspector shows hierarchy + locators; verify accessibility ids exist.

**13. Cloud farms:** capabilities point to remote URL; scale device coverage without owning devices.

**14. Flakiness:** animations, timing, device variance, popups, network. Fix: waits, disable animations, stable ids.

**15. Appium 2.0:** drivers/plugins installed separately, base path /, decoupled ecosystem.
