"""Advanced Python reference solutions. Run: pytest -v"""
import json, time, functools
import pytest


def is_palindrome(s):
    s = "".join(c.lower() for c in s if c.isalnum())
    return s == s[::-1]

def chunk(lst, n):
    return [lst[i:i+n] for i in range(0, len(lst), n)]

def merge_dicts(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
    return out

def flatten_deep(x):
    out = []
    for i in x:
        out.extend(flatten_deep(i)) if isinstance(i, list) else out.append(i)
    return out

def first_duplicate(lst):
    seen = set()
    for x in lst:
        if x in seen: return x
        seen.add(x)
    return None

def retry(times=3):
    def deco(fn):
        @functools.wraps(fn)
        def wrap(*a, **k):
            for i in range(times):
                try: return fn(*a, **k)
                except Exception:
                    if i == times - 1: raise
        return wrap
    return deco

class Cart:
    def __init__(self): self.items = {}
    def add(self, name, qty):
        if qty < 0: raise ValueError("qty negative")
        self.items[name] = self.items.get(name, 0) + qty
    def total(self): return sum(self.items.values())


def test_palindrome(): assert is_palindrome("Race car")
def test_chunk(): assert chunk([1,2,3,4,5],2) == [[1,2],[3,4],[5]]
def test_merge(): assert merge_dicts({"a":1},{"a":2,"b":3}) == {"a":3,"b":3}
def test_flatten(): assert flatten_deep([1,[2,[3,[4]]]]) == [1,2,3,4]
def test_dup(): assert first_duplicate([1,2,3,2]) == 2

@retry(3)
def flaky(state={"n":0}):
    state["n"] += 1
    if state["n"] < 2: raise RuntimeError("boom")
    return "ok"

def test_retry(): assert flaky() == "ok"
def test_cart(): c=Cart(); c.add("x",2); assert c.total()==2

def test_json_roundtrip(tmp_path):
    p = tmp_path/"d.json"; p.write_text(json.dumps({"a":1}))
    assert json.loads(p.read_text()) == {"a":1}

def test_monkeypatch(monkeypatch):
    monkeypatch.setattr(time,"time",lambda:42)
    assert time.time()==42

@pytest.mark.parametrize("n,exp",[(1,True),(2,True)],ids=["one","two"])
def test_ids(n,exp): assert (n>0)==exp
