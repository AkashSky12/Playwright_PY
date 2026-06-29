# Python + Pytest Exercises (Days 1–3)

Type everything. No copy-paste. Aim: finish all 20. Solutions in `solutions/`.

## Block A — Core Python (Day 1)
1. Make a list of 5 fruits. Print the 1st, last, and total count.
2. Loop over the fruits and print each in UPPERCASE.
3. Make a dict for a user: name, email, age. Update age. Print all key/value pairs.
4. Write `is_even(n)` returning True/False. Test it with 4 and 7.
5. Write `fizzbuzz(n)` printing 1..n, "Fizz" for /3, "Buzz" for /5, "FizzBuzz" for both.
6. Reverse the string "automation" using slicing.
7. Count vowels in "selenium playwright appium".
8. Given `[3,1,4,1,5,9,2,6]`, get sorted, max, min, and unique values.
9. Write `safe_divide(a,b)` that returns None on divide-by-zero (use try/except).
10. Read your name + age from `input()`, print "Akash is 30".

## Block B — Functions & Classes (Day 2)
11. `BankAccount` class: `deposit`, `withdraw` (no overdraft), `balance`. Test it.
12. Function `word_count(text)` returning dict of word -> count.
13. Function `flatten([[1,2],[3,4]])` -> `[1,2,3,4]`.
14. Comprehension: squares of 1..10 that are even.
15. `Stack` class with push, pop, peek, is_empty.

## Block C — Pytest (Day 3) — write these in `test_*.py` files
16. Write 3 `test_` functions asserting on your `is_even`, `safe_divide`, `fizzbuzz`.
17. Add a `@pytest.fixture` returning a fresh `BankAccount`, use it in 2 tests.
18. Use `@pytest.mark.parametrize` to test `add(a,b)` with 5 cases.
19. Write a test that asserts an exception: `with pytest.raises(ZeroDivisionError):`.
20. Run `pytest -v`, then `pytest -k bank`, then `pytest --maxfail=1`. Note the output.

## Definition of Done
- `pytest -v` shows all green.
- You can explain: fixture vs parametrize, assert vs raises.
