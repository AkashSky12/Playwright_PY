# Playwright Exercises (Days 4–7)

Practice sites: https://demo.playwright.dev/todomvc, https://www.saucedemo.com, https://the-internet.herokuapp.com

## Block A — Basics (Day 4)
1. Open playwright.dev, assert title contains "Playwright".
2. Open saucedemo.com, login `standard_user` / `secret_sauce`, assert URL has `inventory`.
3. Add 1 product to cart, assert cart badge shows "1".
4. Take a screenshot after login.
5. On herokuapp `/login`, fail login with bad creds, assert error message visible.

## Block B — Locators & assertions (Day 5)
6. On todomvc, add 3 todos, assert "3 items left".
7. Complete 1 todo, assert "2 items left".
8. Use `get_by_role` for at least 3 elements (no CSS).
9. On saucedemo, sort products Z→A, assert first item name.
10. Use `expect(...).to_have_text` and `to_be_visible` at least twice each.

## Block C — Page Object Model (Day 6)
11. Build `LoginPage` class with a `login(user, pass)` method.
12. Build `InventoryPage` with `add_to_cart(name)` and `cart_count()`.
13. Rewrite exercises 2–3 using your page objects.
14. Add a `conftest.py` fixture that returns a logged-in page.

## Block D — Data-driven + reporting (Day 7)
15. Parametrize login: valid, locked_out_user, wrong password — assert each result.
16. Add `pytest --tracing=on`, trigger a failure, open the trace.
17. Run `pytest --headed` then headless. Note speed difference.
18. Write a full flow: login → add 2 items → checkout → assert "Thank you".

## Done when: `pytest` green, you have 1 conftest.py, 2 page objects, 1 parametrized test.
