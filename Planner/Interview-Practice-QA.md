# Interview Practice — Questions & Model Answers

Companion to [Interview-Prep-Plan.md](Interview-Prep-Plan.md) and [Interview-Prep-Resources-Checklist.md](Interview-Prep-Resources-Checklist.md).

**How to use:** Cover the answer, attempt it out loud, then compare. Model answers are *frameworks* — replace numbers/details with your own truth. Behavioural answers use **STAR** (Situation, Task, Action, Result).

---

## Part 1 — Testing Fundamentals

**Q1. What's the difference between Test Strategy, Test Plan, Test Scenario, and Test Case?**
> - **Test Strategy** — high-level, organisation/product-wide document describing the *overall approach* to testing (levels, types, tools, environments, entry/exit criteria). Rarely changes.
> - **Test Plan** — project/release-specific: scope, schedule, resources, deliverables, risks. Derived from the strategy.
> - **Test Scenario** — a high-level "what to test" (e.g., "verify checkout with an expired card").
> - **Test Case** — the detailed steps, data, and expected result to execute a scenario.
> *Tie-in:* "At Quinta I authored strategies and plans from business requirements for Siemens; at Solve.Care I translated grooming-session requirements into scenarios and cases with full RTM traceability."

**Q2. Severity vs Priority — with an example.**
> Severity = technical impact of the defect; Priority = business urgency to fix.
> - High severity, low priority: app crashes on a rarely used legacy browser.
> - Low severity, high priority: company logo misspelled on the homepage.
> *Tie-in:* severity-based triage during my Pole To Win game-testing releases.

**Q3. What is shift-left testing and why does it matter?**
> Moving testing activities earlier in the SDLC — reviewing requirements, writing tests before/alongside code, running automation on every commit. It catches defects when they're cheapest to fix and gives developers fast feedback.
> *Tie-in:* "At Domino's I enforced quality gates in GitHub Actions so tests ran on every PR, not just at the end."

**Q4. How do you decide what to automate?**
> Automate tests that are: repetitive, run frequently (regression/smoke), stable, high-risk/business-critical, and data-driven. Avoid automating: one-off tests, rapidly changing UI, exploratory/UX judgement, and tests where automation cost exceeds value. I use the test pyramid — most coverage at unit/API level, fewer slow UI E2E tests.

**Q5. What metrics prove your automation adds value?**
> Test coverage, defect escape rate (bugs reaching production), regression execution time saved, defect detection percentage, flaky-test rate, and automation ROI (manual hours saved).
> *Tie-in:* "My GenAI agents cut test-authoring effort ~40% per sprint — measured against baseline authoring time."

---

## Part 2 — Playwright (Python)

**Q6. Why Playwright over Selenium?**
> Playwright has built-in **auto-waiting** (waits for elements to be actionable — fewer flaky tests), a single API across Chromium/Firefox/WebKit, browser contexts for fast isolated parallel tests, built-in network interception/mocking, and a powerful trace viewer for debugging. Selenium has a larger ecosystem and broader language/grid support. Choice depends on team skills and needs.
> *Tie-in:* "I chose Playwright (Python) for Domino's 30+ storefronts because auto-waiting drastically reduced flakiness across many environments."

**Q7. What locator strategy do you prefer and why?**
> User-facing, resilient locators first: `get_by_role`, `get_by_label`, `get_by_test_id`. These survive DOM/style changes and mirror how users interact. Avoid brittle absolute XPath. I enforce `data-testid` conventions with developers where possible.

**Q8. How did you architect your Playwright framework for 30+ countries?**
> Page Object Model + fixtures for setup/teardown; a config layer driving base URLs, locale, and credentials per market via environment variables; data-driven tests; parallel execution with sharding in CI; Allure/HTML reporting; retries + trace-on-failure for triage. Common flows abstracted so a new market is mostly config, not new code.

**Q9. How do you handle flaky tests?**
> Root-cause first: rely on auto-waiting instead of hard sleeps, use proper web-first assertions, isolate test data, avoid shared state, mock unstable third-party calls, and stabilise the environment. Use retries as a safety net (not a fix) and monitor a flaky-test dashboard to fix persistent offenders.

**Q10. How do you test APIs within Playwright?**
> Playwright's `request` fixture makes API calls directly — useful for setup (seed data), teardown, and hybrid tests where I hit an API and validate the UI reflects it, or intercept/mock network responses to test edge cases deterministically.

---

## Part 3 — Selenium (Java) & TestNG

**Q11. Explain the waits in Selenium.**
> - **Implicit wait** — global; polls the DOM for a set time before throwing NoSuchElement.
> - **Explicit wait** (`WebDriverWait` + `ExpectedConditions`) — waits for a specific condition on a specific element.
> - **Fluent wait** — explicit wait with configurable polling frequency and ignored exceptions.
> Best practice: prefer explicit/fluent; don't mix implicit + explicit (can cause unpredictable timeouts).

**Q12. How is your Selenium framework structured?**
> Maven project, Page Object Model + Page Factory, TestNG for execution (annotations, groups, priorities, parallel via testng.xml), data providers for data-driven tests, listeners for logging/screenshots on failure, and reporting (Extent/Allure) piped into TestRail + Jira.
> *Tie-in:* "Built this from zero at Solve.Care with automated reporting into TestRail/Jira, giving stakeholders real-time quality visibility."

**Q13. What's new in Selenium 4?**
> W3C WebDriver protocol standard (better cross-browser stability), relative locators (above/below/near), native Chrome DevTools Protocol access (network, geolocation, performance), and improved Grid.

---

## Part 4 — API, Contract & SQL

**Q14. Walk me through testing a REST API.**
> Validate: status codes, response body/schema, headers, response time, and negative cases (invalid auth, bad payloads, boundary data). Chain requests (create → read → update → delete) and verify state. Tools: Postman for exploratory/collections, REST Assured for automation in the framework, Swagger/OpenAPI as the contract source.

**Q15. What is contract testing and when do you use it?**
> Contract testing verifies that a consumer and provider agree on the API contract (endpoints, schemas, fields) — catching breaking changes without full integration environments. Vital in microservices where services deploy independently.
> *Tie-in:* "At Solve.Care I did blockchain API contract testing on a live patient-facing platform, plus healthcare device interoperability validation for BMI, heart-rate, and ECG data."

**Q16. Write a SQL query to find duplicate emails in a users table.**
> ```sql
> SELECT email, COUNT(*) AS cnt
> FROM users
> GROUP BY email
> HAVING COUNT(*) > 1;
> ```
> *Follow-up — join example:* "To list orders with customer names: `SELECT o.id, c.name FROM orders o JOIN customers c ON o.customer_id = c.id;`"

**Q17. How do you use SQL in QA?**
> Back-end data validation: confirm a UI action persisted correctly, verify counts/aggregations, check for orphaned/duplicate records, validate data integrity between front-end and back-end.
> *Tie-in:* "Data validation across MySQL and PostgreSQL at Quinta."

---

## Part 5 — CI/CD & Accessibility

**Q18. Describe a CI/CD pipeline you built.**
> On every PR and release branch, GitHub Actions checks out code, installs dependencies, runs linting, then runs the Playwright suite (functional + accessibility) in parallel across a browser matrix. Results and traces are published as artifacts; a quality gate blocks merge/deploy on failure. Secrets are stored in GitHub Secrets.
> *Tie-in:* "This eliminated manual execution across 30+ Domino's production environments and gave developers instant feedback."

**Q19. GitHub Actions vs Jenkins — when would you pick each?**
> GitHub Actions: tightly integrated with GitHub, YAML-based, hosted runners, low setup — great for GitHub-hosted projects. Jenkins: self-hosted, highly extensible via plugins, full control, better for complex on-prem/enterprise pipelines and legacy environments.
> *Tie-in:* "GitHub Actions at Domino's; Jenkins at Quinta for enterprise client pipelines."

**Q20. Explain WCAG 2.1 AA and how you test for it.**
> WCAG is built on four principles — **Perceivable, Operable, Understandable, Robust (POUR)**. AA is the common legal/industry compliance target. I automate a large subset with **axe-core integrated into Playwright**, surfacing violations as first-class CI defects. But automation only catches ~30–40% of issues, so I complement it with manual keyboard-navigation and screen-reader checks for things like logical focus order and meaningful alt text.
> *Tie-in:* "Enforced WCAG 2.1 AA across all European web properties at Domino's."

**Q21. What are the limits of automated accessibility testing?**
> Tools like axe catch programmatically detectable issues (missing alt, contrast, ARIA misuse) but can't judge context — e.g., whether alt text is *meaningful*, whether focus order is *logical*, or whether content makes sense to a screen-reader user. Those need manual/assistive-tech testing.

---

## Part 6 — GenAI / AI-Augmented QA (your differentiator)

**Q22. Walk me through building your GenAI QA agent from zero.**
> **S:** QA at Domino's spanned 11+ markets; manual test authoring was a bottleneck. **T:** Reduce authoring effort while keeping quality high. **A:** I built custom GenAI agents that generate test cases from requirements/acceptance criteria, create synthetic test data, and suggest exploratory scenarios. I engineered structured prompts, kept a human-in-the-loop review step, and validated AI output against real coverage. **R:** Cut manual test-authoring effort ~40% per sprint while maintaining coverage and speeding release validation.

**Q23. How do you stop AI from generating bad or hallucinated tests?**
> Human-in-the-loop review is mandatory — AI drafts, engineers validate. I use grounded prompts (feed real requirements/specs rather than open-ended asks), few-shot examples of good test cases, structured output formats, and validation against acceptance criteria and existing coverage. I also monitor for redundant or low-value generated cases.

**Q24. What are the risks of using GenAI in QA?**
> Hallucinated/incorrect tests, over-reliance eroding critical thinking, data privacy (never feed sensitive/PII data to external models), bias, and non-determinism. Mitigations: governance policies, human review gates, using approved/secure models, and treating AI as an accelerator, not a replacement for QA judgement.

**Q25. Where do you see AI in QA heading?** *(opinion / leadership signal)*
> Toward AI-augmented engineers, not AI-replaced ones: self-healing locators, intelligent test selection (running only impacted tests), automated root-cause analysis, and agentic exploratory testing. The QA role shifts toward strategy, prompt/agent design, and validating AI output — quality ownership stays human.

---

## Part 7 — Behavioural (STAR)

**Q26. Tell me about yourself.**
> "I'm a senior quality engineering leader with 10+ years building automation frameworks and, more recently, GenAI-augmented QA. At Domino's I built AI QA agents from zero and a Playwright framework serving 30+ European storefronts. Before that I led a 10-person QA team across three geographies at Solve.Care on a blockchain healthcare platform, and architected hybrid web/mobile frameworks for enterprise clients like Siemens at Quinta. I'm strongest at scaling automation, embedding quality into CI/CD, and now bringing AI into the QA workflow responsibly."

**Q27. Your biggest professional achievement.**
> *(STAR)* **S:** Domino's had heavy manual test-authoring across many markets. **T:** I was tasked as primary automation engineer to modernise the approach. **A:** I pioneered GenAI QA agent infrastructure from zero and architected a production Playwright framework with accessibility built in and CI quality gates. **R:** ~40% reduction in test-authoring effort per sprint, faster release validation across 30+ environments, and accessibility violations tracked as first-class defects.

**Q28. A time you delivered under a tight deadline.**
> *(STAR — Siemens award)* **S:** A high-complexity Siemens project at Quinta with a compressed timeline. **T:** Own the CI/CD pipeline, release quality gates, and post-launch sign-off end to end. **A:** I prioritised risk-based automation coverage, set up the Jenkins pipeline for continuous execution, and drove disciplined triage. **R:** Delivered on the compressed deadline with full ownership — recognised with a personal Client Appreciation Award from Siemens (2020)."

**Q29. A time you led a team through difficulty.**
> *(STAR)* **S:** At Solve.Care I managed 10 QA engineers across three geographies with concurrent delivery tracks. **T:** Keep quality and cadence consistent across time zones. **A:** I standardised automation methodology and reporting (TestRail/Jira), owned sprint planning and defect triage, and facilitated ceremonies across four concurrent sprints. **R:** Improved delivery cadence and on-time release rates with consistent release sign-off quality."

**Q30. A time you drove adoption of a new tool or process.**
> *(STAR — AI adoption)* **S:** GenAI was new and unproven for QA at Domino's. **T:** Introduce it without risking quality. **A:** I built a small proof of concept, defined a human-in-the-loop validation process, showed measurable authoring-time savings, and presented results to senior stakeholders. **R:** Secured buy-in and rolled out AI QA agents across markets with ~40% authoring-effort reduction."

**Q31. A time you failed or would decide differently.**
> Pick a real example. Framework: own it honestly, focus on the **learning and the change you made afterward**. E.g., an early over-reliance on brittle UI tests → learned to push coverage down to the API layer per the test pyramid, reducing flakiness and maintenance.

**Q32. A conflict with a developer or stakeholder.**
> *(STAR)* Focus on data over opinion: "A developer disputed a defect's priority. I reframed it around user/business impact with evidence (repro steps, affected user segment), agreed on objective severity/priority criteria, and we aligned. It also led to a shared triage rubric that reduced future disputes."

**Q33. Why do you want this role / to leave your current one?**
> Keep it positive and forward-looking. Tie to growth: broader scope, deeper AI-in-QA charter, a domain/product you're excited about, or leadership scale. Never criticise a current/past employer.

---

## Part 8 — Smart Questions to Ask the Interviewer

1. How is the QA/quality function structured, and where does automation ownership sit?
2. What does the current test automation and CI/CD maturity look like?
3. How is the team exploring AI in the testing/QA workflow?
4. What are the biggest quality challenges the team is facing right now?
5. How do you measure QA success here — what metrics matter?
6. What does the first 90 days look like for this role?
7. What's the balance between hands-on work and leadership/mentoring in this role?

---

*Drill 3–5 questions per session out loud. After each mock, log fumbles in a "questions I fumbled" note and revisit before the real interview.*
