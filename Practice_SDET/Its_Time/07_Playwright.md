# Playwright — Senior SDET Interview Q&A

## Questions
1. Why Playwright over Selenium?
2. Auto-waiting & web-first assertions?
3. Locators best practices?
4. Browser, context, page — difference?
5. Fixtures in pytest-playwright?
6. Handling auth/session reuse?
7. Network interception/mocking?
8. Parallelism & isolation?
9. Trace viewer & debugging?
10. Page Object Model in PW?
11. Handling iframes, tabs, downloads?
12. Codegen — use & caution?
13. expect() vs assert?
14. CI integration & reporting?
15. Visual & API testing in PW?

## Answers
**1. Why:** auto-wait, fast, multi-browser, network mock, contexts isolation, trace viewer — fewer flaky tests.

**2. Auto-wait:** actions wait for actionable; expect() retries until timeout — no manual sleeps.

**3. Locators:** get_by_role/label/text/test_id over CSS/xpath; user-facing, resilient.

**4. Browser/context/page:** browser = process; context = isolated session (cookies); page = tab. New context per test = clean state.

**5. Fixtures:** page/context/browser auto-provided; override with conftest for login state.

**6. Auth reuse:** storage_state save once, reuse across tests — skip repeated logins.

**7. Network:** route() to mock/stub APIs, block resources, test error states.

**8. Parallel:** pytest-xdist; contexts isolate; fast.

**9. Trace:** --tracing=on; show-trace zip = screenshots+DOM+network for debugging.

**10. POM:** classes wrap locators+actions; same idea, cleaner with locators.

**11. iframes/tabs/downloads:** frame_locator, context.expect_page, expect_download.

**12. Codegen:** record actions to bootstrap; refactor before commit, don't ship raw.

**13. expect vs assert:** expect auto-retries (web-first); assert is one-shot.

**14. CI:** headless, HTML/JUnit report, artifacts on fail, shard.

**15. Visual/API:** to_have_screenshot; request fixture for API calls + UI in one test.
