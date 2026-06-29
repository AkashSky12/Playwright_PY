# Appium — Advanced Exercises (Part 2)

App: ApiDemos-debug.apk (Android) or calculator. Cloud optional.

## Block D — Interactions
1. Scroll to an off-screen list item via UiScrollable, tap it.
2. Long-press an element; assert context menu.
3. Swipe through onboarding carousel (3 screens).
4. Toggle a switch; assert state.
5. Enter text, hide keyboard, assert value persists.

## Block E — Robustness
6. Explicit wait for element after navigation.
7. Auto-grant permissions via capability; assert no dialog.
8. Rotate device, assert layout still works.
9. Handle an unexpected system popup gracefully.
10. Restart app mid-test (noReset) keep state.

## Block F — Framework
11. conftest fixture: driver create/quit per test.
12. CalculatorScreen page object with add/sub/mul.
13. Parametrize 3 calc ops via page object.
14. Cap config for local vs cloud (BrowserStack) toggle.
15. Screenshot on failure hook.

## Done: scroll/swipe/toggle done, page object + parametrize green.
