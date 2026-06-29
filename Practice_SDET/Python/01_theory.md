# Python for SDET — Theory (read once, 30 min)

You don't need to be a developer. You need ~20% of Python that covers 90% of test code.

## 1. Variables & types
```python
name = "Akash"      # str
age = 30            # int
price = 9.99        # float
ok = True           # bool
nothing = None      # null
```

## 2. Collections (you'll use these constantly)
```python
nums = [1, 2, 3]                 # list (ordered, mutable)
nums.append(4); nums[0]          # 1
user = {"name": "A", "age": 30}  # dict (key/value) — THE most used in tests
user["name"]                     # "A"
coords = (1, 2)                  # tuple (fixed)
unique = {1, 2, 2}               # set -> {1,2}
```

## 3. Control flow
```python
if age > 18: print("adult")
elif age == 18: print("just")
else: print("minor")

for n in nums: print(n)
for k, v in user.items(): print(k, v)
i = 0
while i < 3: i += 1
```

## 4. Functions
```python
def add(a, b=0):       # b has default
    return a + b
add(2, 3)              # 5
```

## 5. Classes (Page Object Model needs these)
```python
class Calculator:
    def __init__(self, start=0):  # constructor
        self.value = start        # self = instance
    def add(self, n):
        self.value += n
        return self.value
c = Calculator(); c.add(5)        # 5
```

## 6. Exceptions
```python
try:
    1 / 0
except ZeroDivisionError as e:
    print("caught", e)
finally:
    print("always runs")
```

## 7. String tricks
```python
f"Hello {name}"            # f-string formatting
"a,b,c".split(",")         # ['a','b','c']
"  hi  ".strip()           # "hi"
"abc".upper()              # "ABC"
"abc".startswith("a")      # True
```

## 8. Comprehensions (read & recognize)
```python
[x*2 for x in nums]            # [2,4,6]
[x for x in nums if x > 1]     # filter
```

## 9. PYTEST — the test runner (this is your bread & butter)
```python
# file must be test_*.py ; functions test_*
def test_add():
    assert add(2, 3) == 5

import pytest
@pytest.fixture
def calc():            # setup, reusable
    return Calculator()

def test_calc(calc):   # fixture injected
    assert calc.add(2) == 2

@pytest.mark.parametrize("a,b,exp", [(1,1,2),(2,3,5)])
def test_many(a,b,exp):
    assert add(a,b) == exp
```
Run: `pytest -v` | `pytest test_x.py::test_add` | `pytest -k add`

## IGNORE for now
async, decorators (except fixtures), generators internals, metaclasses, typing deep dive.

➡️ Now do `02_exercises.md`.
