# API Automation incl. Postman — Senior SDET Q&A

## Questions
1. REST principles & HTTP methods?
2. Status codes you validate?
3. Idempotency: PUT vs POST vs PATCH?
4. What to assert in an API test?
5. Postman: collections, environments, variables?
6. Pre-request vs Tests scripts in Postman?
7. How to chain requests / pass token?
8. Newman & CI integration?
9. Auth types (Basic, Bearer, OAuth2, API key)?
10. RestAssured/REST API test structure?
11. Schema validation?
12. Data-driven API tests?
13. Handling rate limits/retries?
14. Mocking & contract testing?
15. GraphQL vs REST testing?

## Answers
**1. REST/HTTP:** Stateless, resource-based. GET read, POST create, PUT replace, PATCH partial, DELETE remove.

**2. Codes:** 200 ok, 201 created, 204 no content, 400 bad, 401 unauth, 403 forbidden, 404 not found, 409 conflict, 429 rate-limit, 500 server.

**3. Idempotency:** GET/PUT/DELETE idempotent (same result repeated). POST not. PATCH usually not.

**4. Assert:** status, body fields, schema, response time, headers, error contracts, negative cases.

**5. Postman:** Collection groups requests; environments hold base_url/token; vars at global/collection/env/local scope.

**6. Scripts:** Pre-request runs before (set token); Tests run after (`pm.test`, `pm.expect`). Store with `pm.environment.set`.

**7. Chain:** Login -> capture token in Tests -> reuse via `{{token}}` in next request header.

**8. Newman:** CLI runner `newman run coll.json -e env.json` in Jenkins/GitHub Actions; HTML report.

**9. Auth:** Basic (base64), Bearer (token header), OAuth2 (token endpoint flow), API key (header/query). Refresh tokens for long runs.

**10. RestAssured:** `given().header().body().when().post().then().statusCode(201).body("id",notNullValue())`.

**11. Schema:** JSON Schema validation in RestAssured/pytest jsonschema to catch contract drift.

**12. Data-driven:** CSV/JSON datasets via Newman iterations or @parametrize.

**13. Rate limit/retry:** honor 429, backoff, retry idempotent calls only.

**14. Mock/contract:** WireMock/Postman mock servers; Pact for consumer-driven contracts.

**15. GraphQL:** Single endpoint, query body; assert on requested fields; test schema, errors, depth.
