"""Reference solutions for Python exercises. Run: pytest -v"""
import pytest


def is_even(n):
    return n % 2 == 0


def fizzbuzz(n):
    out = []
    for i in range(1, n + 1):
        if i % 15 == 0: out.append("FizzBuzz")
        elif i % 3 == 0: out.append("Fizz")
        elif i % 5 == 0: out.append("Buzz")
        else: out.append(str(i))
    return out


def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return None


def add(a, b):
    return a + b


def word_count(text):
    counts = {}
    for w in text.split():
        counts[w] = counts.get(w, 0) + 1
    return counts


def flatten(nested):
    return [x for row in nested for x in row]


class BankAccount:
    def __init__(self):
        self.balance = 0
    def deposit(self, amt):
        self.balance += amt
    def withdraw(self, amt):
        if amt > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amt


# ---- Tests ----
def test_is_even():
    assert is_even(4) and not is_even(7)

def test_safe_divide():
    assert safe_divide(10, 2) == 5
    assert safe_divide(1, 0) is None

def test_fizzbuzz():
    assert fizzbuzz(5) == ["1", "2", "Fizz", "4", "Buzz"]

@pytest.fixture
def account():
    return BankAccount()

def test_deposit(account):
    account.deposit(100)
    assert account.balance == 100

def test_overdraw(account):
    with pytest.raises(ValueError):
        account.withdraw(50)

@pytest.mark.parametrize("a,b,exp", [(1,1,2),(2,3,5),(0,0,0),(-1,1,0),(10,5,15)])
def test_add(a, b, exp):
    assert add(a, b) == exp
