# Python — Senior SDET Interview Q&A

## Questions
1. List vs tuple vs set vs dict?
2. Mutable vs immutable types?
3. *args / **kwargs?
4. Shallow vs deep copy?
5. Decorators — use in tests?
6. Generators & yield?
7. List/dict comprehensions?
8. Exception handling best practices?
9. is vs ==?
10. Pytest fixtures, scope, conftest?
11. Parametrize & markers?
12. Context managers (with)?
13. Virtualenv & dependency mgmt?
14. GIL & threading vs multiprocessing?
15. OOP: classmethod vs staticmethod vs instance?

## Answers
**1. Collections:** list ordered mutable; tuple ordered immutable; set unique unordered; dict key-value. Dict for test data.

**2. Mutable/immutable:** mutable=list,dict,set; immutable=int,str,tuple. Affects fixtures/defaults.

**3. args/kwargs:** *args positional tuple, **kwargs keyword dict — flexible helpers/wrappers.

**4. Copy:** shallow copies refs; deep copies nested. `copy.deepcopy` for isolated test data.

**5. Decorators:** wrap functions: @fixture, @parametrize, retry, timing. Used everywhere in pytest.

**6. Generators:** lazy iter, memory efficient; yield streams data; for large datasets.

**7. Comprehensions:** `[x for x in xs if ...]`, `{k:v for ...}` concise transforms in assertions.

**8. Exceptions:** catch specific, finally cleanup, pytest.raises for negative tests, avoid bare except.

**9. is vs ==:** is identity, == value. Use is for None.

**10. Fixtures:** setup/teardown; scopes function/class/module/session; conftest = shared, auto-discovered.

**11. Parametrize/markers:** data-driven; markers tag/skip/xfail/select (`-m smoke`).

**12. Context managers:** `with` ensures cleanup (files, drivers); __enter__/__exit__.

**13. Env:** venv isolation, requirements.txt/poetry, pin versions for stable CI.

**14. GIL:** one thread runs Python bytecode at a time; use multiprocessing for CPU, threading/async for IO; parallel tests via pytest-xdist.

**15. Methods:** instance(self), classmethod(cls factory), staticmethod (utility, no state).
