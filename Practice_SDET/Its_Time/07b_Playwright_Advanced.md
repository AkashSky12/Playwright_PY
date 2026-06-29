# Playwright — Advanced/Scenario Q&A (Part 2)

## Questions
1. retain trace only on failure?
2. test 2 users in same test (2 contexts)?
3. mock API + verify UI?
4. wait for response then assert?
5. handle download/upload?
6. shadow DOM in PW?
7. drag and drop?
8. mobile emulation?
9. auth state across suite?
10. flaky network retry?
11. component vs e2e in PW?
12. soft assertions?
13. parallel sharding in CI?
14. global setup/teardown?
15. why no implicit waits needed?

## Answers
**1.** --tracing=retain-on-failure; open with show-trace.
**2.** two contexts -> two pages, independent sessions.
**3.** page.route() return stub, assert UI renders it.
**4.** page.expect_response(url) then assert body.
**5.** expect_download / set_input_files.
**6.** PW pierces shadow DOM automatically with locators.
**7.** locator.drag_to(target).
**8.** device descriptor in context (iPhone 13).
**9.** storage_state file reused via fixture/global setup.
**10.** route abort/retry; expect retries; backend mock.
**11.** component fast isolated; e2e full flow.
**12.** expect.soft().to_*; collect all fails.
**13.** --shard=1/3 across CI jobs.
**14.** pytest fixtures session scope; PW global setup project.
**15.** locators auto-wait actionable; expect auto-retries.
