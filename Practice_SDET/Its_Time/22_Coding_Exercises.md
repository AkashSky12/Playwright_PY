# Coding Round — SDET Whiteboard Exercises + Solutions

Most SDET interviews include 1–2 easy/medium coding problems. Solve in Python, explain Big-O.

## Problems
1. Reverse words in a sentence.
2. Count occurrences of each char.
3. Two-sum (return indices).
4. Anagram check.
5. FizzBuzz.
6. First non-repeating char.
7. Remove duplicates, keep order.
8. Find missing number in 1..n.
9. Max & 2nd max in one pass.
10. Valid parentheses (stack).
11. Merge two sorted lists.
12. Is palindrome.

## Solutions
```python
def reverse_words(s): return " ".join(s.split()[::-1])

from collections import Counter
def char_count(s): return Counter(s)

def two_sum(nums, t):
    seen = {}
    for i, n in enumerate(nums):
        if t - n in seen: return [seen[t-n], i]
        seen[n] = i

def is_anagram(a, b): return Counter(a) == Counter(b)

def fizzbuzz(n):
    return ["FizzBuzz" if i%15==0 else "Fizz" if i%3==0 else "Buzz" if i%5==0 else str(i) for i in range(1,n+1)]

def first_unique(s):
    c = Counter(s)
    return next((ch for ch in s if c[ch]==1), None)

def dedupe(lst): 
    seen=set(); return [x for x in lst if not (x in seen or seen.add(x))]

def missing(nums, n): return n*(n+1)//2 - sum(nums)

def two_max(nums):
    a=b=float("-inf")
    for x in nums:
        if x>a: a,b=x,a
        elif x>b: b=x
    return a,b

def valid_parens(s):
    pairs={")":"(","]":"[","}":"{"}; st=[]
    for c in s:
        if c in "([{": st.append(c)
        elif not st or st.pop()!=pairs[c]: return False
    return not st

def merge_sorted(a,b):
    out=[]; i=j=0
    while i<len(a) and j<len(b):
        out.append(a[i] if a[i]<b[j] else b[j])
        if a[i]<b[j]: i+=1
        else: j+=1
    return out+a[i:]+b[j:]

def palindrome(s): return s==s[::-1]
```

## Drill: re-solve each from memory in <5 min. State Big-O aloud.
