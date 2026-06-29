# Python + Pytest — Advanced Exercises (Part 2)

Harder than `02_exercises.md`. These mirror real interview/whiteboard tasks. Type, run, refactor.

## Block D — Strings & data wrangling
1. `is_palindrome(s)` ignoring case + spaces ("Race car" -> True).
2. `most_common_word(text)` return the top word + count.
3. `merge_dicts(a, b)` summing values of shared keys.
4. `group_by_first_letter(words)` -> dict letter -> [words].
5. `chunk(lst, n)` split a list into n-sized chunks.
6. Parse `"a=1;b=2;c=3"` into a dict.
7. `flatten_deep([1,[2,[3,[4]]]])` -> [1,2,3,4] (recursion).
8. Find the first duplicate in a list, O(n).

## Block E — Files, JSON, config
9. Write a dict to `data.json`, read it back, assert equal.
10. Read a CSV of users, return list of dicts.
11. Build a `Config` class loading from env vars with defaults.
12. Write a log decorator `@timeit` that prints function run time.

## Block F — OOP / patterns
13. `@retry(times=3)` decorator that re-runs a flaky function.
14. Singleton class (return same instance every time).
15. `Cart` class: add/remove/total, raise on negative qty.

## Block G — Pytest pro
16. Fixture with `scope="module"`; prove it runs once.
17. `conftest.py` fixture used by 2 test files.
18. Parametrize with `ids=[...]` for readable names.
19. `@pytest.mark.skipif` + `@pytest.mark.xfail` — one each.
20. Use `tmp_path` fixture to test file writing.
21. Mock an external call with `monkeypatch`.
22. `pytest -n auto` with pytest-xdist — run in parallel.

## Done: `pytest -v` green, you used fixtures/mark/monkeypatch/tmp_path/decorators.
