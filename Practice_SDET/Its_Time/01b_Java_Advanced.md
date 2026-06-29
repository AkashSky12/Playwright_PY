# Java — Advanced Q&A (Part 2)

## Questions
1. equals/hashCode contract?
2. Comparable vs Comparator?
3. ArrayList vs LinkedList performance?
4. fail-fast vs fail-safe iterators?
5. ConcurrentHashMap vs HashMap?
6. Optional usage?
7. functional interfaces & Predicate/Function?
8. Stream: map vs flatMap?
9. try-with-resources?
10. immutability — how to build?
11. ThreadLocal use in framework?
12. volatile vs synchronized?
13. memory: heap vs stack?
14. garbage collection basics?
15. design pattern examples in tests?

## Answers
**1.** Equal objects must have equal hashCode; override both. Else HashMap/Set break.
**2.** Comparable = natural order (compareTo); Comparator = external/custom order.
**3.** ArrayList O(1) get; LinkedList O(1) insert/delete, slow random access.
**4.** fail-fast throws on concurrent mod (ArrayList); fail-safe works on copy (CopyOnWrite).
**5.** ConcurrentHashMap thread-safe segmented; HashMap not safe for parallel.
**6.** Optional avoids null: `opt.orElse(default)`, `.map()`.
**7.** Predicate<T> bool, Function<T,R> map, Consumer, Supplier — lambdas.
**8.** map 1:1 transform; flatMap flattens nested streams.
**9.** auto-closes resources; driver/files cleanup.
**10.** final class, final fields, no setters, defensive copies.
**11.** ThreadLocal<WebDriver> isolates driver per parallel thread.
**12.** volatile visibility; synchronized mutual exclusion.
**13.** heap = objects; stack = method frames/locals.
**14.** GC frees unreachable objects; gen young/old.
**15.** Singleton driver, Factory, PageObject, Builder for test data.
