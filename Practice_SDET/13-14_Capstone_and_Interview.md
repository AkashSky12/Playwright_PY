# Days 13–14 — Capstone + Interview Prep

## Capstone mini-project (build this, put on GitHub)
A small framework that touches all 4 skills:
1. **API**: register a user on reqres.in, store the token (pytest fixture).
2. **UI**: log into saucedemo, add 2 items, checkout (Page Object Model).
3. **Data-driven**: parametrize the login with 3 users.
4. **conftest.py**: shared fixtures, screenshots-on-failure.
5. **README**: how to run, what it tests. This README = your interview demo.

Structure:
```
capstone/
  conftest.py
  pages/login_page.py
  pages/inventory_page.py
  tests/test_api.py
  tests/test_ui.py
  README.md
```
Run with: `pytest -v --tracing=on`

## Interview questions — know cold
1. Fixture vs parametrize? → setup/teardown vs data-driven cases.
2. Why Playwright over Selenium? → auto-wait, faster, less flaky.
3. What's Page Object Model? → separate locators/actions from tests; reuse + maintain.
4. How validate an API? → status, body, schema, time, headers.
5. Best mobile locator? → accessibility id (stable, cross-platform).
6. How handle flaky tests? → explicit waits, retries, stable locators, no sleeps.
7. CI/CD? → tests run on every PR, fail fast, report; e.g. GitHub Actions.
8. assert vs expect? → expect() auto-retries (Playwright); assert is one-shot.

## Final checklist before "done"
- [ ] All 4 solution test files run green
- [ ] You built the capstone yourself (not copied)
- [ ] You can whiteboard a Page Object from memory
- [ ] You can write a parametrized test in 2 min
- [ ] You can explain the 8 questions above out loud

That's it. You're functional. Go get the job.
