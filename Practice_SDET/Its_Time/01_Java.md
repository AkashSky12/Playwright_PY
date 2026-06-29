# Java — Senior SDET Interview Q&A

## Questions
1. Difference between `==` and `.equals()`?
2. String vs StringBuilder vs StringBuffer?
3. What is the JVM, JRE, JDK?
4. Explain OOP pillars with test examples.
5. Interface vs abstract class — when to use which?
6. Collections: List vs Set vs Map, and key implementations?
7. HashMap internals — how does it work?
8. Checked vs unchecked exceptions?
9. What is `final`, `static`, `this`, `super`?
10. Java 8 features you use in automation?
11. How does Stream API help in tests?
12. Multithreading basics — when in tests?
13. Singleton pattern for WebDriver?
14. Generics — why useful?
15. How do you read config / properties files?

## Answers
**1. == vs equals:** `==` compares references (memory address); `.equals()` compares values. Strings: always use `.equals()`. Override `equals()`+`hashCode()` together for POJOs.

**2. String/StringBuilder/StringBuffer:** String is immutable (new object each change). StringBuilder is mutable, fast, not thread-safe. StringBuffer is mutable + thread-safe (slower). Build dynamic test data with StringBuilder.

**3. JDK/JRE/JVM:** JVM runs bytecode; JRE = JVM + libraries; JDK = JRE + compiler/tools. You code with JDK, ship JRE, run on JVM.

**4. OOP pillars:** Encapsulation (private fields + getters — Page Objects), Inheritance (BaseTest -> tests), Polymorphism (overriding driver methods), Abstraction (interface for browser actions).

**5. Interface vs abstract:** Interface = pure contract, multiple inheritance, default methods (Java 8). Abstract class = shared state + partial impl. Use interface for capabilities, abstract for a base with common code (e.g., BasePage).

**6. Collections:** List (ordered, dupes, ArrayList/LinkedList), Set (unique, HashSet/TreeSet), Map (key-value, HashMap/LinkedHashMap/TreeMap). Tests: List for elements, Map for test data.

**7. HashMap internals:** Array of buckets; key hashCode -> index; collisions via linked list, converts to balanced tree after 8 entries (Java 8). O(1) avg get/put. Bad hashCode = O(n).

**8. Exceptions:** Checked = compile-time, must handle (IOException). Unchecked = runtime (NullPointer, NoSuchElement). Selenium throws mostly unchecked.

**9. Keywords:** final = no change/override; static = class-level; this = current instance; super = parent. WebDriver often static/singleton.

**10. Java 8:** lambdas, streams, Optional, method refs, default methods, functional interfaces — clean ExpectedConditions and data filtering.

**11. Streams:** `list.stream().filter(...).map(...).collect()` — filter web elements, transform API responses, assertions on collections.

**12. Multithreading:** Parallel test execution; ThreadLocal<WebDriver> keeps drivers isolated per thread in TestNG parallel runs.

**13. Singleton WebDriver:** One driver instance via ThreadLocal so parallel threads stay isolated; avoid global shared state.

**14. Generics:** Type safety + reuse: `List<WebElement>`, generic utility `<T> T waitFor(...)`. No casting, compile-time checks.

**15. Config:** `Properties p = new Properties(); p.load(new FileInputStream("config.properties"));` then `p.getProperty("baseUrl")`. Senior: env-based + system properties override.
