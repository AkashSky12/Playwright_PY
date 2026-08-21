# Interview Practice — Question Bank Vol. 5 (Deep Technicals, Patterns & Coding-Lite)

Fifth set of drill questions with model answers. No overlap with Vols. 1–4. Focus: framework internals, design patterns, advanced SQL/Git, programming/coding-lite, and fresh behavioural scenarios. Behavioural = **STAR**.

Companion to [Interview-Practice-QA.md](Interview-Practice-QA.md), [Vol2](Interview-Practice-QA-Vol2.md), [Vol3](Interview-Practice-QA-Vol3.md), [Vol4](Interview-Practice-QA-Vol4.md).

---

## Part 1 — Framework Internals (Playwright, Selenium, TestNG, Cucumber)

**Q1. How do Playwright fixtures work and why prefer them over setup/teardown methods?**
> Fixtures are dependency-injected, lazily instantiated resources (page, context, custom ones like `logged_in_page`). They only run when a test requests them, compose cleanly, and scope precisely (function/session). Benefits over classic setup/teardown: no shared mutable state, automatic teardown, and reuse across tests without inheritance chains.

**Q2. Explain sync vs async in Playwright Python and when you'd choose each.**
> The sync API wraps async under the hood and reads linearly — best for most test suites and readability. The async API (`async_playwright`) suits high-concurrency scenarios or when integrating with an async codebase. For QA suites I default to sync for clarity unless there's a concrete concurrency need.

**Q3. What actually happens with Playwright auto-waiting?**
> Before acting, Playwright waits for the element to pass actionability checks — attached, visible, stable (not animating), enabled, and receiving events (not obscured). Web-first assertions (`expect(...).to_be_visible()`) auto-retry until timeout. This removes most manual waits and is the core reason flakiness drops versus raw Selenium.

**Q4. Selenium: StaleElementReferenceException — cause and fix?**
> The DOM re-rendered after you located an element, invalidating the reference. Fix: re-locate the element just before interacting (don't cache WebElements across actions), use explicit waits for the fresh element, or use Page Factory's lazy proxies. Root cause is usually acting on an element captured before an AJAX/DOM update.

**Q5. When and why use JavascriptExecutor in Selenium?**
> As a fallback when the standard API can't act — scrolling to an element, clicking an element the WebDriver considers not-interactable, reading DOM properties, or setting values on tricky inputs. Use sparingly: JS clicks bypass real user-interaction checks and can hide genuine bugs (e.g., an element a real user couldn't actually click).

**Q6. TestNG: how do you control execution order and dependencies?**
> `priority` for ordering, `dependsOnMethods`/`dependsOnGroups` for dependencies (skips dependents if the prerequisite fails), `groups` for logical suites, and `testng.xml` for suite/parallel config. Best practice: keep tests independent; heavy dependency chains are a smell that hurts parallelisation.

**Q7. How do you implement retry-on-failure in TestNG?**
> Implement `IRetryAnalyzer` with a max-retry count and attach it via `@Test(retryAnalyzer=...)` or a listener globally. Use it as a safety net for genuinely transient failures — not to paper over flaky tests, which should be root-caused and fixed.

**Q8. Cucumber: explain hooks, tags, and Scenario Outline.**
> **Hooks** (`@Before`/`@After`, taggable) run setup/teardown around scenarios. **Tags** (`@smoke`, `@regression`) select subsets to run. **Scenario Outline + Examples** parametrise a scenario with a data table for data-driven BDD. Background sets shared preconditions. Keep step definitions reusable and business-readable.

---

## Part 2 — Design Patterns in Automation

**Q9. Which design patterns do you use in test frameworks and why?**
> - **Page Object Model** — encapsulate page structure/actions; isolates UI change.
> - **Factory** — create driver/browser instances by config (cross-browser).
> - **Singleton** — single WebDriver/config instance per thread (careful with parallelism → ThreadLocal).
> - **Builder / Fluent** — readable test-data construction and chained page actions.
> - **Strategy** — swap behaviours (e.g., different auth methods per market).
> *Tie-in:* "My multi-market Domino's framework leaned on POM + factory + config-strategy so a new market was mostly configuration."

**Q10. How do you make a Singleton driver safe for parallel execution?**
> Use `ThreadLocal<WebDriver>` so each thread gets its own instance instead of sharing one — a plain Singleton across parallel threads causes cross-test interference. Set the driver into ThreadLocal in setup and remove/quit in teardown per thread.

**Q11. What is the Fluent/Builder pattern good for in tests?**
> Readable, chainable APIs: `loginPage.enterUser(u).enterPassword(p).submit()` or `UserBuilder().withRole("admin").build()`. It improves test readability and makes optional test-data fields explicit without giant constructors.

---

## Part 3 — Advanced SQL

Tables: `orders(id, customer_id, amount, status, created_at)`, `customers(id, name, region)`.

**Q12. Running total of order amount per customer (window function).**
> ```sql
> SELECT customer_id, id, amount,
>        SUM(amount) OVER (PARTITION BY customer_id ORDER BY created_at) AS running_total
> FROM orders;
> ```

**Q13. Rank customers by spend within each region (window + partition).**
> ```sql
> SELECT c.region, c.name, SUM(o.amount) AS spend,
>        RANK() OVER (PARTITION BY c.region ORDER BY SUM(o.amount) DESC) AS region_rank
> FROM customers c
> JOIN orders o ON o.customer_id = c.id
> GROUP BY c.region, c.name;
> ```

**Q14. Use a CTE to find customers whose total spend exceeds 1000.**
> ```sql
> WITH totals AS (
>   SELECT customer_id, SUM(amount) AS total
>   FROM orders
>   GROUP BY customer_id
> )
> SELECT c.name, t.total
> FROM totals t
> JOIN customers c ON c.id = t.customer_id
> WHERE t.total > 1000;
> ```

**Q15. What's the difference between WHERE and HAVING, and DELETE vs TRUNCATE vs DROP?**
> WHERE filters rows before aggregation; HAVING filters groups after. DELETE removes rows (logged, can WHERE, rollback-able); TRUNCATE removes all rows fast (minimal logging, resets identity, no WHERE); DROP removes the whole table/structure.

**Q16. Why do indexes matter for QA, and what's the downside?**
> Indexes speed up reads/lookups (relevant when validating large datasets or query performance). Downside: they slow writes and use storage. For QA, understanding indexes helps diagnose slow queries and validate that performance-critical paths are indexed.

**Q17. What is a transaction and ACID?**
> A transaction groups operations so they succeed or fail as a unit. **ACID:** Atomicity (all-or-nothing), Consistency (valid state to valid state), Isolation (concurrent transactions don't corrupt each other), Durability (committed data survives crashes). Relevant when testing multi-step operations and rollback behaviour.

---

## Part 4 — Git & Version Control (advanced)

**Q18. Merge vs rebase — when do you use each?**
> Merge preserves history and creates a merge commit — safe for shared branches. Rebase rewrites commits onto a new base for a linear history — clean for local feature branches before merging. Golden rule: never rebase commits that others have already pulled (rewriting shared history breaks their branches).

**Q19. Revert vs reset — and which is safe on a pushed branch?**
> `git revert` creates a new commit that undoes a previous one — safe for shared/pushed branches. `git reset` moves the branch pointer (and optionally discards changes) — rewrites history, so only safe on local, unpushed commits. On a pushed branch, always revert.

**Q20. How do you resolve a merge conflict properly?**
> Pull/rebase early to minimise them. When one occurs, open the conflicted files, understand *both* changes (don't blindly accept one side), integrate the correct combined result, remove conflict markers, re-run tests, then commit. Blind resolution is how bugs sneak in.

**Q21. What are Git hooks and how are they useful in QA/CI?**
> Scripts that run on Git events — e.g., `pre-commit` to run linters/quick tests, `pre-push` to block broken pushes. They shift quality left to the developer's machine before CI even runs, catching issues earliest.

---

## Part 5 — Programming / Coding-Lite (common QA screens)

**Q22. Reverse a string / check palindrome (Python).**
> ```python
> def is_palindrome(s: str) -> bool:
>     s = ''.join(c.lower() for c in s if c.isalnum())
>     return s == s[::-1]
> ```

**Q23. Count word/character frequency in a string.**
> ```python
> from collections import Counter
> def char_freq(s: str) -> dict:
>     return dict(Counter(s.replace(" ", "")))
> # words: Counter(s.split())
> ```

**Q24. Find duplicates in a list.**
> ```python
> def find_duplicates(items: list) -> list:
>     seen, dupes = set(), set()
>     for x in items:
>         (dupes if x in seen else seen).add(x)
>     return list(dupes)
> ```

**Q25. FizzBuzz (still asked — narrate as you code).**
> ```python
> for n in range(1, 101):
>     out = ("Fizz" if n % 3 == 0 else "") + ("Buzz" if n % 5 == 0 else "")
>     print(out or n)
> ```

**Q26. Find the first non-repeating character.**
> ```python
> from collections import Counter
> def first_unique(s: str):
>     counts = Counter(s)
>     for c in s:
>         if counts[c] == 1:
>             return c
>     return None
> ```

**Q27. Two-sum (know the hash-map approach).**
> ```python
> def two_sum(nums, target):
>     seen = {}
>     for i, n in enumerate(nums):
>         if target - n in seen:
>             return [seen[target - n], i]
>         seen[n] = i
>     return []
> ```
> *Talk through: brute force O(n²) → hash map O(n). Interviewers care about your reasoning, not just the answer.*

---

## Part 6 — Behavioural (fresh STAR scenarios)

**Q28. Tell me about a time you had to advocate for quality/tech debt against feature pressure.**
> *(STAR)* **S:** Mounting flaky tests and brittle locators were eroding trust and slowing releases while features kept getting prioritised. **T:** Get investment in framework health. **A:** I quantified the cost — hours lost to false failures and manual re-runs — and proposed a time-boxed stabilisation effort with clear ROI. **R:** Refactored to resilient locators and proper isolation, restored a trustworthy gate, and sped releases. I made the *business case* for quality, not just an engineering plea."

**Q29. Describe onboarding into a new team/tech stack and getting productive fast.**
> *(STAR)* **S:** Joining Domino's with a new market context and building GenAI QA from scratch — no template existed. **T:** Deliver value quickly. **A:** I front-loaded learning (docs, codebase, stakeholders), shipped a small proof of concept early to learn by doing, and validated direction with stakeholders before scaling. **R:** Went from zero to a production GenAI QA agent infrastructure with measurable impact."

**Q30. Tell me about a cross-functional conflict you resolved.**
> *(STAR)* **S:** Product and engineering disagreed on release readiness with QA in the middle. **T:** Reach an aligned, defensible decision. **A:** I anchored the conversation on objective quality-gate criteria and risk data rather than opinions, facilitated a shared go/no-go, and documented the rationale. **R:** Aligned decision, seamless deployment, and a reusable criteria rubric that reduced future friction."

**Q31. A time you took ownership of something outside your job description.**
> *(STAR — Siemens)* **S:** A high-complexity Siemens project needed end-to-end delivery ownership beyond pure QA. **T:** Ensure quality delivery on a compressed deadline. **A:** I took on the CI/CD pipeline, release quality gates, and post-launch sign-off — not just test execution. **R:** Delivered on time; Siemens gave me a personal Client Appreciation Award (2020)."

**Q32. Describe a time you had to give constructive feedback to a peer or report.**
> Framework: private, specific, timely, and behaviour-focused. "A team member's tests lacked meaningful assertions — 'page loads' isn't a real check. I paired with them, showed the risk of false confidence, and we reworked the assertions together. I framed it as raising our shared bar, not criticism, and followed up to confirm the improvement stuck."

**Q33. What's a professional decision you're most proud of?**
> "Betting early on GenAI for QA when it was unproven. I could have waited for it to mature, but I experimented, built a proof of concept, and turned it into production infrastructure that cut authoring effort ~40%. Being early and rigorous — pairing innovation with a human-in-the-loop safety process — is the decision I'm proudest of."

---

## Part 7 — Rapid-Fire Vol. 3 (know these cold)

- **`==` vs `is` in Python?** `==` compares value; `is` compares identity (same object).
- **List vs tuple vs set?** Mutable ordered / immutable ordered / mutable unordered-unique.
- **Time complexity of dict/set lookup?** O(1) average.
- **Deep vs shallow copy?** Shallow copies references; deep copies nested objects too.
- **Exception handling in Python?** `try/except/else/finally`; catch specific exceptions, not bare `except`.
- **What is a fixture (pytest)?** Reusable setup/teardown injected into tests via arguments.
- **Assert in pytest vs unittest?** pytest uses plain `assert`; unittest uses `self.assertEqual` etc.
- **PATCH vs PUT?** PATCH = partial update; PUT = full replace.
- **Cookies vs localStorage vs session token?** Cookie (sent with requests) / browser key-value store / server-side auth token.
- **What is CORS?** Browser policy controlling cross-origin requests; misconfig causes blocked API calls.
- **DDL vs DML?** Data Definition (CREATE/ALTER/DROP) vs Data Manipulation (SELECT/INSERT/UPDATE/DELETE).
- **Primary key vs unique key vs foreign key?** Unique + not null identifier / unique (nullable) / reference to another table's key.

---

*Drill routine: pick 5 technical + 2 coding + 3 behavioural per session, out loud and timed. Narrate your reasoning on coding questions. Log fumbles; revisit before every round.*
