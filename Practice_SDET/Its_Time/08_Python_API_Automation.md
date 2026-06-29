# Python API Automation — Senior SDET Q&A

## Questions
1. requests library essentials?
2. How to validate JSON response?
3. Session objects — why?
4. Auth handling in requests?
5. JSON schema validation in Python?
6. Data-driven API tests with pytest?
7. Fixtures for base_url/token?
8. Retries & timeouts?
9. File upload/download?
10. Testing pagination?
11. Mocking APIs (responses/requests-mock)?
12. Validating headers & cookies?
13. Performance check inside functional test?
14. Structuring an API test framework?
15. Reporting & CI?

## Answers
**1. requests:** get/post/put/patch/delete; params, json=, headers; `r.status_code`, `r.json()`, `r.elapsed`.

**2. Validate JSON:** `data=r.json(); assert data["id"]==1`; check keys/types/values.

**3. Session:** `s=requests.Session()` reuses connections + headers/cookies; faster, holds auth.

**4. Auth:** headers={"Authorization":"Bearer tok"}; HTTPBasicAuth; OAuth fetch token fixture.

**5. Schema:** `jsonschema.validate(instance, schema)` catches contract drift.

**6. Data-driven:** @pytest.mark.parametrize with ids/datasets; CSV/JSON inputs.

**7. Fixtures:** session-scoped base_url + auth token; inject into tests.

**8. Retry/timeout:** requests timeout=; urllib3 Retry adapter for idempotent calls + backoff.

**9. Files:** files={"f":open(...)} upload; stream download + verify.

**10. Pagination:** loop pages, aggregate, assert total/last page.

**11. Mock:** responses/requests-mock to stub endpoints; test error/edge.

**12. Headers/cookies:** assert content-type, cache, set-cookie.

**13. Perf:** assert r.elapsed.total_seconds() < SLA inside functional test.

**14. Structure:** clients/ (api wrappers), tests/, conftest fixtures, data/, schema/, config per env.

**15. Reporting/CI:** pytest-html/Allure, JUnit xml, run on PR, fail fast.
