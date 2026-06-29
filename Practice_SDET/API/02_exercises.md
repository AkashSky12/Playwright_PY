# API Testing Exercises (Days 8–10)

Base APIs: https://jsonplaceholder.typicode.com (JP) and https://reqres.in

## Block A — GET (Day 8)
1. GET /users/1, assert status 200 and `name` field exists.
2. GET /users, assert it returns a list of 10 users.
3. GET /users/999, assert status 404.
4. GET /posts/1/comments, assert all comments have a `postId` of 1.
5. Assert response time of /users is under 2 seconds.

## Block B — POST/PUT/DELETE (Day 9)
6. POST /posts with title+body, assert status 201 and id returned.
7. PUT /posts/1 with new title, assert status 200 and updated title.
8. PATCH /posts/1 with only body, assert it changed.
9. DELETE /posts/1, assert status 200.
10. POST reqres.in/api/login with valid creds, assert a token is returned.

## Block C — Validation & data-driven (Day 10)
11. Validate /users/1 schema: id(int), name(str), email(str), address(dict).
12. Parametrize: loop users 1–5, all return 200.
13. Assert every user email contains "@".
14. Build a fixture for `BASE_URL` and a `session` with default headers.
15. Chain: create a post (POST) → get its id → GET it back → assert match.

## Done when: `pytest -v` green, you validated status + body + schema + time at least once each.
