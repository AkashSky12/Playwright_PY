# Automation Framework — Python + Playwright (Senior SDET)

## Questions
1. Framework design overview?
2. Folder structure?
3. pytest + pytest-playwright setup?
4. conftest & fixtures?
5. POM in Playwright?
6. Login state reuse?
7. Data-driven & markers?
8. Parallel (xdist) & sharding?
9. Reporting (Allure/HTML)?
10. Screenshots/trace on fail?
11. Config & multi-env?
12. API + UI combined?
13. CI integration?
14. Flaky handling?
15. Best practices?

## Answers
**1. Design:** tests/, pages/, fixtures (conftest), config, data, utils; pytest runner; storage_state auth; Allure.

**2. Structure:** `pages/`, `tests/`, `conftest.py`, `config.py`, `data/`, `pytest.ini`, requirements.txt.

**3. Setup:** `pip install pytest-playwright; playwright install`; page fixture built-in.

**4. conftest:** shared fixtures: base_url, logged_in page, browser opts, hooks.

**5. POM:** classes wrap locators (get_by_role) + actions; BasePage helpers.

**6. Auth reuse:** save storage_state once, load context — skip logins.

**7. Data/markers:** @parametrize datasets; -m smoke/regression.

**8. Parallel:** pytest-xdist -n auto; shard in CI.

**9. Reporting:** allure-pytest / pytest-html; screenshots attached.

**10. On fail:** pytest hook captures screenshot+trace; --tracing=retain-on-failure.

**11. Config:** env vars/.env, base_url per env.

**12. API+UI:** request fixture for setup data, UI for verify.

**13. CI:** headless, install browsers, html/junit, artifacts.

**14. Flaky:** retries plugin sparingly, fix root cause, stable locators, no sleep.

**15. Best practice:** isolation per test, web-first asserts, POM, DRY, fast.
