# Python — Advanced Q&A (Part 2)

## Questions
1. mutable default arg trap?
2. deep dive: GIL impact on tests?
3. async/await — when in tests?
4. dunder methods (__eq__, __repr__)?
5. dataclasses?
6. iterators vs iterables?
7. closures?
8. monkeypatch vs mock?
9. pytest fixture finalize/yield?
10. pytest-xdist parallel issues?
11. requests session reuse?
12. logging config?
13. type hints value?
14. property decorator?
15. memory leak in long suites?

## Answers
**1.** Default `[]`/`{}` shared across calls; use None + create inside.
**2.** One thread bytecode; use xdist/multiprocessing for CPU parallel.
**3.** Async for many IO calls (API) — Playwright async, aiohttp.
**4.** __eq__ compare, __repr__ debug print, __hash__ for sets.
**5.** @dataclass auto init/repr/eq — clean test data models.
**6.** iterable has __iter__; iterator has __next__.
**7.** function remembering enclosing vars — fixtures/factories.
**8.** monkeypatch (pytest) for attrs/env; mock for objects/calls.
**9.** yield = setup before/teardown after; cleaner than finalizer.
**10.** shared state/files; isolate fixtures/tmp_path.
**11.** Session pools conn + keeps headers/cookies, faster.
**12.** logging.basicConfig level/format; per-test logs.
**13.** catch bugs early, IDE help, docs; not runtime enforced.
**14.** @property exposes method as attribute; computed values.
**15.** unclosed drivers/files; cleanup in fixtures.
