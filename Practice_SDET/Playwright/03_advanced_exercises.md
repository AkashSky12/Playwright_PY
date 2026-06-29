# Playwright — Advanced Exercises (Part 2)

Sites: saucedemo.com, the-internet.herokuapp.com, demoqa.com

## Block E — Tricky UI
1. herokuapp `/dynamic_loading/2`: click Start, wait for hidden text, assert it.
2. `/checkboxes`: check both, assert both checked.
3. `/dropdown`: select Option 2, assert selected.
4. `/javascript_alerts`: accept alert, assert result text.
5. demoqa frames: switch into iframe, read text.
6. Open new tab from a link, assert title, close it.
7. Trigger a file download, assert filename.
8. Upload a file, assert success.

## Block F — Robustness
9. Add a custom expect timeout; force a failure; read the trace.
10. Mock an API with `page.route`, return fake JSON, assert UI uses it.
11. Block images/css via route, measure speedup.
12. Save storage_state after login, reuse in a 2nd test (no re-login).
13. Soft-assert style: collect 3 checks, report all failures.

## Block G — Framework
14. conftest fixture: parametrized browser (chromium/firefox).
15. Page object with 5 locators using only get_by_* (no css).
16. Data-driven checkout: 3 datasets via parametrize.
17. Screenshot + trace on failure via a pytest hook.
18. Run `pytest -n 2` parallel; confirm isolation.

## Done: route mock works, storage_state reused, parallel green, trace captured.
