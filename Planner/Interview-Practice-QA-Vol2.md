# Interview Practice — Question Bank Vol. 2 (Advanced & Scenario-Based)

Second set of drill questions with model answers, building on [Interview-Practice-QA.md](Interview-Practice-QA.md). These go deeper — advanced technical, scenario/troubleshooting, and senior/leadership behavioural. Cover the answer, attempt aloud, then compare. Behavioural = **STAR**.

---

## Part 1 — Advanced Test Automation & Architecture

**Q1. How do you decide between UI, API, and unit tests for a given scenario?**
> I follow the **test pyramid**: push coverage to the lowest reliable layer. Business logic → unit tests (fast, cheap). Service contracts and integrations → API tests (stable, no browser). Only true end-to-end user journeys → UI tests (slow, brittle, expensive). For a checkout flow I'd unit-test price calculation, API-test the order service, and keep one UI E2E for the critical happy path.

**Q2. Your UI test suite takes 90 minutes. How do you get it under 15?**
> Diagnose first, then: (1) parallelise across workers/shards in CI, (2) move coverage down to API/unit level, (3) remove redundant/overlapping tests, (4) use API/DB calls for setup instead of clicking through the UI, (5) mock slow third-party dependencies, (6) run only impacted tests on PRs (test selection) and the full suite nightly, (7) reuse authenticated state instead of logging in each test.

**Q3. How do you design a framework to support 30+ markets/locales?**
> A config-driven layer: base URL, locale, currency, and credentials externalised per market (env vars / JSON / YAML). Common page objects and flows shared; market-specific differences handled via configuration, not new code. Localised test data sets. Tags to run a subset per market. This is exactly how I structured the Domino's European framework — onboarding a new market was mostly configuration.

**Q4. How do you keep locators maintainable across a large suite?**
> Centralise locators in page objects (never inline in tests), prefer role/label/test-id over brittle XPath, agree on a `data-testid` convention with developers, and review locators in PRs. This isolates UI change impact to one file per page.

**Q5. What's your approach to test data management?**
> Prefer isolated, self-cleaning data per test (create via API in setup, delete in teardown) to avoid inter-test dependencies. Use factories/builders for data generation, synthetic data for volume, and never rely on shared mutable state or pre-existing prod-like records that others can change.
> *Tie-in:* "My GenAI agents at Domino's generated synthetic test data automatically."

**Q6. How do you test something non-deterministic (e.g., AI output, recommendations)?**
> Assert on properties/invariants rather than exact values: schema correctness, value ranges, required fields present, no forbidden content, response within SLA. Use golden-set sampling with human review, and statistical thresholds rather than strict equality.

**Q7. How do you handle testing across browsers and devices at scale?**
> Playwright covers Chromium/Firefox/WebKit from one API; run them as a CI matrix. For real devices/mobile, Appium plus a device cloud. Prioritise by real user analytics — test the browser/device mix that actually matters to the business rather than everything.

---

## Part 2 — Scenario & Troubleshooting

**Q8. A test passes locally but fails in CI. How do you debug it?**
> Check environment differences: headless vs headed, viewport/screen size, timing (CI is slower → waits), test data state, timezone/locale, missing env vars/secrets, and parallel-execution race conditions. I use Playwright's trace viewer and CI artifacts (screenshots/video/logs) to see exactly what happened, then reproduce with the same config locally.

**Q9. A critical bug is found the day before release. Walk me through your response.**
> Assess severity/priority and blast radius first. Reproduce and document clearly. Convene the right people (dev, PM, release owner) for a go/no-go call with data. Options: hotfix + retest, feature-flag off, or defer release. Communicate transparently to stakeholders, add a regression test so it never recurs, and run a blameless retro afterward.
> *Tie-in:* "I owned release sign-off and quality gates at Quinta and Solve.Care, so these calls were mine to facilitate."

**Q10. Half your suite is flaky and the team has stopped trusting it. What do you do?**
> Trust is the real problem. Quarantine flaky tests out of the blocking gate so green means green again. Track flakiness with data (a dashboard). Root-cause each: replace hard sleeps with web-first assertions, fix test isolation/data, stabilise the environment, mock unstable dependencies. Fix or delete — a deleted flaky test is better than a lying one. Re-earn trust with a stable, fast gate.

**Q11. Production had an outage from a bug that testing missed. How do you respond as QA lead?**
> Blameless root-cause: why did it escape? Missing coverage, environment gap, or untestable area? Add the missing test at the right layer, improve monitoring/observability so we catch it faster next time, and feed the learning into the strategy. Focus on the system, not blame — escaped defects are process signals.

**Q12. Developers say automation slows them down. How do you win them over?**
> Make quality *their* fast feedback loop, not a gate that blocks them. Fast, reliable CI (minutes not hours), clear failure reports, tests that catch real bugs, and shift-left collaboration (write tests with them, agree test-ids together). Show data: bugs caught pre-merge, time saved on regression. When automation is fast and trustworthy, developers pull for it.

**Q13. How would you introduce automation to a team that has none?**
> Start with a risk-based pilot on the highest-value, most-repetitive regression path to show quick ROI. Pick tools matching team skills. Build a thin, maintainable framework, wire it into CI, and make results visible. Grow coverage incrementally, train the team, and set standards. Avoid boiling the ocean.
> *Tie-in:* "I built frameworks from zero three times — Domino's, Solve.Care, Quinta."

---

## Part 3 — API, Security, Performance & Data

**Q14. What negative and edge cases do you test on an API?**
> Invalid/expired auth, missing required fields, wrong data types, boundary values, oversized payloads, malformed JSON, unsupported methods, rate limiting, idempotency on retries, and correct error codes/messages. Verify the API fails safely and doesn't leak internal details.

**Q15. How do you approach basic security testing as a QA engineer?**
> OWASP Top 10 awareness: test authentication/authorisation (can a user access another's data?), input validation (injection, XSS), sensitive-data exposure in responses/logs, and proper HTTPS. Verify role-based access controls. Deeper pen-testing goes to security specialists, but QA owns the first line — auth, authz, and input handling.

**Q16. When do you add performance testing, and what do you measure?**
> Shift performance left for critical, high-traffic paths. Measure response time (p50/p95/p99), throughput, error rate under load, and resource saturation. Types: load (expected), stress (breaking point), soak (memory leaks over time), spike. Set SLAs and gate on them.

**Q17. How do you validate a complex data pipeline / back-end flow?**
> Trace data end to end: input → transformation → storage → output. Reconcile counts and checksums at each stage, validate schema and referential integrity, test transformation rules with known inputs, and check idempotency and failure recovery.
> *Tie-in:* "At Solve.Care I validated healthcare device data — BMI, heart-rate, ECG — for interoperability and integrity on a patient-facing platform."

---

## Part 4 — GenAI / AI-Augmented QA (deeper)

**Q18. How would you evaluate whether an AI-generated test suite is actually good?**
> Measure it like any suite: does it detect seeded/mutation-injected defects (mutation testing)? Coverage of requirements and code paths, absence of redundant/trivial cases, maintainability, and false-positive rate. AI generation without validation just creates volume — I gate generated tests through human review and effectiveness metrics.

**Q19. How do you prevent sensitive data leaking to an LLM?**
> Never send PII/PHI or secrets to external models. Use data masking/synthetic data, approved/enterprise-hosted models with data-retention guarantees, prompt-level guardrails, and governance policies. In healthcare (Solve.Care context) this is non-negotiable for compliance.

**Q20. Give an example of a prompt you'd write to generate test cases.**
> A grounded, structured prompt: provide the acceptance criteria + a few example test cases (few-shot), specify the output format (Gherkin or a table with steps/expected result), ask for positive, negative, boundary, and edge cases, and constrain scope. Then a human reviews and prunes. Grounding + examples + structure + review is what keeps quality high.

**Q21. Isn't AI going to replace QA engineers?**
> No — it changes the role. AI accelerates authoring, data generation, and triage, but quality judgement, risk assessment, test strategy, and validating AI output stay human. The engineers who thrive are those who direct AI well. That's the future I'm already building toward.

---

## Part 5 — Leadership & Behavioural (Senior)

**Q22. How do you mentor and grow your QA engineers?**
> *(STAR)* **S:** At Solve.Care I led 10 engineers across three geographies with varied skill levels. **T:** Raise the whole team's automation capability. **A:** I ran hands-on framework training, paired on real tickets, set coding/review standards, and gave stretch ownership with support. **R:** Reduced ramp-up time and standardised quality output across distributed teams — I did the same peer-training at Quinta for in-house and offshore QA.

**Q23. How do you handle a low performer on your team?**
> Diagnose first — skill gap, clarity gap, or motivation? Set clear, specific expectations and a short feedback loop, provide support/training, and document progress. Most improve with clarity and coaching. If not, escalate fairly and transparently. Address it early and privately, never let it fester and hurt team morale.

**Q24. Describe a time you influenced a decision without authority.**
> *(STAR — AI adoption)* **S:** GenAI in QA was unproven and I didn't own the roadmap. **T:** Convince stakeholders to invest. **A:** I built a small proof of concept, quantified authoring-time savings, presented results to senior European market leadership, and addressed risk with a human-in-the-loop process. **R:** Won buy-in and rolled out AI QA agents across markets — ~40% authoring-effort reduction. I led through evidence and demonstration, not title.

**Q25. How do you align QA milestones with business releases?**
> *(STAR)* **S:** Multiple concurrent product streams at Domino's. **T:** Ensure quality gates matched release timelines. **A:** I mapped QA milestones to business releases, defined entry/exit quality gates, and coordinated cross-functional product and engineering teams so testing wasn't a last-minute bottleneck. **R:** Seamless multi-region deployments with consistent quality across 30+ environments.

**Q26. Tell me about a disagreement with your manager or a senior stakeholder.**
> Keep it professional and evidence-based. Framework: "I disagreed on cutting regression scope to hit a date. I presented the risk with data — the escape-rate impact — proposed a risk-based subset as a compromise, and we aligned on a middle path. I voiced the concern respectfully, backed it with data, then committed to the decision."

**Q27. How do you present quality/QA status to executives?**
> *(STAR)* **S:** Senior programme stakeholders at Domino's needed release confidence. **T:** Communicate quality clearly to non-technical leaders. **A:** I focused on business-relevant metrics — release readiness, risk, coverage of critical journeys, accessibility compliance — not raw test counts, using visuals and clear go/no-go recommendations. **R:** Delivered executive-level QA presentations that built stakeholder confidence in release quality.

**Q28. A time you had to make a trade-off between quality and speed.**
> Framework: acknowledge the tension is real. "Under a compressed Siemens deadline at Quinta, I couldn't test everything, so I prioritised risk-based coverage on the highest-impact areas, was transparent about what was deferred, and owned the sign-off decision with the team. We shipped on time — and it earned a client appreciation award." Quality is about managing risk intelligently, not perfectionism.

**Q29. How do you stay current in a fast-moving field?**
> Official docs and release notes, community (Ministry of Testing, testing blogs), hands-on experimentation (how I got into GenAI QA early), and learning from my distributed teams. I prioritise depth in fundamentals that don't change and stay curious about tools that do.

**Q30. Where do you see yourself / your impact in this role?**
> Forward-looking and role-specific: scaling quality engineering, embedding AI responsibly into the QA workflow, mentoring engineers, and making quality a fast enabler rather than a gate. Tie it to the company's actual challenges (research these beforehand).

---

## Part 6 — Rapid-Fire (know these cold)

- **Assertion vs verification?** Assertion stops the test on failure; verification (soft assert) logs and continues.
- **Hard vs soft assert (TestNG)?** Hard fails immediately; `SoftAssert` collects failures until `assertAll()`.
- **POM benefit?** Separates locators/actions from tests → maintainable, reusable, readable.
- **Idempotent request?** Same request repeated yields the same result (GET, PUT, DELETE); POST usually isn't.
- **200 vs 201 vs 204?** OK / Created / No-Content-success.
- **400 vs 401 vs 403 vs 404?** Bad request / Unauthenticated / Forbidden / Not found.
- **Smoke vs sanity?** Smoke = build stability (wide, shallow); sanity = targeted check after a change (narrow, deep).
- **Regression vs retest?** Retest = confirm a specific fix; regression = confirm nothing else broke.
- **WHERE vs HAVING?** WHERE filters rows before grouping; HAVING filters after aggregation.
- **INNER vs LEFT JOIN?** INNER = matches only; LEFT = all left rows + matched right (NULLs otherwise).
- **Explicit vs implicit wait?** Explicit = condition-specific; implicit = global element-poll timeout.
- **WCAG POUR?** Perceivable, Operable, Understandable, Robust.

---

*Drill routine: 5 technical + 3 behavioural per session, out loud and timed. Log fumbles and revisit before every round.*
