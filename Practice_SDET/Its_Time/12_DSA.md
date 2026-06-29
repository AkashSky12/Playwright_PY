# DSA — Senior SDET Interview Q&A

## Questions
1. Time/space complexity (Big-O)?
2. Array vs linked list?
3. Stack vs queue?
4. HashMap — how/why O(1)?
5. Reverse a string/array?
6. Find duplicates?
7. Two-sum?
8. Anagram check?
9. First non-repeating char?
10. Sorting basics?
11. Binary search?
12. Recursion vs iteration?
13. Find max/min/2nd max?
14. Palindrome?
15. Why DSA for SDET?

## Answers
**1. Big-O:** growth rate. O(1)<O(log n)<O(n)<O(n log n)<O(n^2). Aim low.

**2. Array vs list:** array O(1) index, costly insert; linked list O(1) insert, O(n) access.

**3. Stack/queue:** LIFO vs FIFO; undo vs scheduling.

**4. HashMap:** hash key->bucket, O(1) avg lookup; collisions degrade.

**5. Reverse:** `s[::-1]`; two-pointer for array.

**6. Duplicates:** set; if len(set)!=len(list) -> dupes.

**7. Two-sum:** map value->index, check target-x O(n).

**8. Anagram:** sorted equal or Counter equal.

**9. First non-repeat:** Counter then first count==1.

**10. Sort:** O(n log n) merge/quick; know stability.

**11. Binary search:** sorted, halve each step O(log n).

**12. Recursion vs iter:** recursion clean but stack cost; iter efficient.

**13. 2nd max:** track first/second in one pass.

**14. Palindrome:** compare s==s[::-1] / two-pointer.

**15. Why:** writing efficient test utils, data processing, interview screen — easy/medium level enough for SDET.
