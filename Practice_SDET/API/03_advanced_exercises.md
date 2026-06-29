# API Testing — Advanced Exercises (Part 2)

APIs: jsonplaceholder, reqres.in, https://restful-booker.herokuapp.com (auth+CRUD)

## Block D — Auth + CRUD chain
1. restful-booker: POST /auth, capture token.
2. Create a booking (POST), capture id.
3. GET it back, assert fields match.
4. PUT update (with token), assert change.
5. DELETE (with token), assert 201/200, then GET -> 404.

## Block E — Validation depth
6. Validate full schema of /booking/{id} with jsonschema.
7. Negative: bad token -> 403; missing field -> 400.
8. Assert response time < 1s for 5 endpoints.
9. Pagination: page through reqres users, assert total count.
10. Content-Type + cache headers check.

## Block F — Framework
11. Session fixture with base_url + default headers.
12. `ApiClient` class wrapping login/create/get/delete.
13. Parametrize CRUD with 3 datasets.
14. Retry adapter for 429/5xx on GET only.
15. requests-mock: stub an endpoint, test error path offline.

## Done: full CRUD chain green, schema validated, negative cases covered, 1 client class.
