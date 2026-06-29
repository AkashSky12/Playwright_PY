# Appium Exercises (Days 11–12)

Use the official ApiDemos.apk (Android) or any free APK. If no emulator yet, write the code anyway — it's the same skill. Use the calculator app or ApiDemos.

## Block A — Setup & launch (Day 11)
1. Start Appium server (`appium`). Confirm it's on :4723.
2. Write capabilities for an Android emulator launching the calculator.
3. Launch the app from your script; assert the driver session exists.
4. Find any element by ACCESSIBILITY_ID and print its text.
5. Quit the driver cleanly in a teardown.

## Block B — Interactions (Day 12)
6. In a calculator app: tap 7, +, 3, =, assert result is 10.
7. Find element by ID and by XPATH — note which is stabler.
8. Add an explicit WebDriverWait for an element.
9. Swipe/scroll a list, assert a lower item is visible.
10. Build a `conftest.py` fixture that creates+quits the driver per test.

## Block C — POM (bonus)
11. Wrap the calculator in a `CalculatorScreen` page object with `add(a,b)`.
12. Parametrize: test 3 sums via the page object.

## Done when: you can explain capabilities, accessibility id, and the driver lifecycle from memory.
