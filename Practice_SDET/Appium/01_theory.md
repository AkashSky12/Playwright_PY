# Appium Mobile Automation — Theory (read once, 30 min)

Mobile testing. Learn LAST and lighter — most jobs are 70% web/API, 30% mobile. Know the concepts cold even if your env isn't fully set up.

## What Appium is

Appium drives real/emulated phones using the same WebDriver protocol Playwright/Selenium use. One client (Python) → Appium server → device.

## Setup (heavy — be patient)

```bash
pip install Appium-Python-Client pytest
npm install -g appium
appium driver install uiautomator2   # Android
# Android: install Android Studio + create an emulator (AVD)
# iOS: needs macOS + Xcode + xcdriver (skip if no Mac)
appium                                # start server on :4723
```

## 1. Capabilities (how you tell Appium what to test)

```python
from appium import webdriver
from appium.options.android import UiAutomator2Options

opts = UiAutomator2Options()
opts.platform_name = "Android"
opts.device_name = "emulator-5554"
opts.app = "/path/to/app.apk"          # or appPackage/appActivity
driver = webdriver.Remote("http://localhost:4723", options=opts)
```

## 2. Locators — order of preference

```python
from appium.webdriver.common.appiumby import AppiumBy
driver.find_element(AppiumBy.ACCESSIBILITY_ID, "login_btn")   # BEST
driver.find_element(AppiumBy.ID, "com.app:id/username")
driver.find_element(AppiumBy.XPATH, "//android.widget.Button")
```

## 3. Actions

```python
el.click(); el.send_keys("text"); el.text
driver.back(); driver.hide_keyboard()
```

## 4. Waits (always explicit, no sleeps)

```python
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((AppiumBy.ID, "home")))
```

## 5. Gestures

```python
driver.swipe(500,1500,500,500)         # scroll up
driver.tap([(100,200)])
```

## 6. POM still applies — same as web, wrap screens in classes.

## Interview must-knows (memorize even without setup)

- Appium = cross-platform, WebDriver protocol, supports Android+iOS+same code.
- Capabilities tell server: platform, device, app.
- Accessibility ID is the most stable locator.
- UiAutomator2 (Android), XCUITest (iOS) are the drivers.

## IGNORE: real-device clouds, parallel grids, deep gesture math, hybrid web-view edge cases.

➡️ Now do `02_exercises.md` — write the code even if you mock the driver.
