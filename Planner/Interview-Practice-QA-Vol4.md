# Interview Practice — Question Bank Vol. 4 (Strategy, Metrics, Infra & Situational)

Fourth set of drill questions with model answers. No overlap with Vols. 1–3. Focus: quality strategy & metrics, test infrastructure, accessibility depth, AI evaluation, and situational/role-play + culture-fit behaviourals. Behavioural = **STAR**.

Companion to [Interview-Practice-QA.md](Interview-Practice-QA.md), [Interview-Practice-QA-Vol2.md](Interview-Practice-QA-Vol2.md), [Interview-Practice-QA-Vol3.md](Interview-Practice-QA-Vol3.md).

---

## Part 1 — Quality Strategy & Metrics

**Q1. What KPIs do you track to prove QA is effective, and which are vanity metrics?**
> **Meaningful:** defect escape rate (bugs reaching prod), mean time to detect/resolve, requirement coverage of critical journeys, automation reliability (flaky rate), regression cycle time, and change-failure rate. **Vanity:** raw test-case count, raw code coverage as a target, and "number of bugs found" in isolation. I optimise for *risk reduced and feedback speed*, not activity volume.

**Q2. How do you build a test strategy for a brand-new product?**
> Start from risk and context: understand the product, users, and business-critical journeys. Define scope, test levels, and the automation-vs-manual split via the test pyramid. Choose tooling to match team skills. Establish environments, test data, CI integration, entry/exit quality gates, and reporting. Set metrics up front. Then socialise it with stakeholders and iterate — a strategy is a living document.
> *Tie-in:* "I authored strategies from business requirements at Quinta and defined org-wide automation methodology at Solve.Care."

**Q3. How do you prioritise what to test when time is limited?**
> Risk-based testing: probability of failure × business impact. Cover critical revenue/user-safety paths first, recently changed and historically defect-prone areas next, then lower-risk features. Be transparent about what's deferred and own the trade-off with data.

**Q4. How do you manage regression suite growth over time?**
> Regularly prune: remove redundant/obsolete tests, merge overlapping ones, and retire tests for deprecated features. Tag by risk/area to run targeted subsets. Move stable checks down to API/unit level. Monitor suite runtime and flaky rate as health signals — an unmaintained regression suite becomes a liability, not an asset.

**Q5. What's your test environment strategy?**
> Environments that mirror production as closely as practical, isolated test data that self-cleans, config parity, and stable third-party stubs/mocks for unreliable dependencies. Ephemeral environments (spun up per PR) are ideal for isolation. Environment instability is a top cause of flaky tests, so I treat it as a first-class concern.

**Q6. How do you calculate and communicate automation ROI?**
> ROI = (manual effort saved + faster feedback value + defects caught earlier) − (build + maintenance cost). I baseline manual regression hours, track hours saved per cycle, and factor in escaped-defect reduction. I present it in business terms — hours and risk, not test counts.
> *Tie-in:* "At Domino's I quantified the GenAI agents' impact as ~40% authoring-effort reduction per sprint against a manual baseline."

---

## Part 2 — Test Infrastructure & Tooling

**Q7. How do you run tests reliably in CI with Docker/containers?**
> Containerise the test runner with pinned browser/dependency versions so local == CI. Use official Playwright/Selenium images, run headless, mount artifacts (traces, screenshots) out for debugging, and keep containers stateless. This kills "works on my machine" drift and makes parallel runners reproducible.

**Q8. Explain Selenium Grid / parallel execution at scale.**
> Grid distributes tests across multiple nodes/browsers via a hub-node (or Selenium 4 router/distributor) model. For scale I containerise nodes, use a cloud grid (or Playwright's built-in parallelism/sharding), and shard the suite across workers. Key: tests must be independent and stateless to parallelise safely.

**Q9. How do you handle secrets and config in CI pipelines securely?**
> Never hard-code secrets — use the CI secret store (GitHub Secrets / Jenkins credentials), inject via environment variables at runtime, scope least-privilege, rotate regularly, and keep them out of logs and artifacts. Config per environment via config files/env vars, secrets separate from config.

**Q10. What does a good CI feedback loop look like?**
> Fast (minutes, via parallelism and layered pyramid), reliable (low flakiness so red means red), and clear (readable failure reports with traces/screenshots pinpointing the cause). Fast PR-level checks + fuller nightly runs. If developers wait too long or can't trust results, they'll route around the gate.

**Q11. How do you make test reports useful for different audiences?**
> Layered reporting: developers get detailed failure traces/logs; leads get trend dashboards (pass rate, flaky rate, coverage); executives get business-framed release-readiness and risk summaries. Automated and always current — pushed into TestRail/Jira so no one waits on manual compilation.

---

## Part 3 — Accessibility Depth

**Q12. Walk me through manual accessibility testing beyond axe-core.**
> Keyboard-only navigation (every interactive element reachable and operable, visible focus, logical order), screen-reader testing (NVDA/VoiceOver — is content announced meaningfully?), colour-contrast and text-resize checks, and verifying ARIA is used correctly (roles/states match behaviour). These catch the ~60% of issues automation can't judge for context.

**Q13. What are common WCAG violations you find and fix?**
> Missing or non-meaningful alt text, insufficient colour contrast, form inputs without labels, non-keyboard-accessible controls, missing focus indicators, improper heading structure, and ARIA misuse. In CI I surface the programmatically detectable ones as first-class defects.
> *Tie-in:* "I enforced WCAG 2.1 AA across all Domino's European properties with axe integrated into Playwright."

**Q14. How do you get developers to care about accessibility?**
> Frame it as user impact and legal/business risk, not a checkbox. Surface violations as first-class CI defects (same treatment as functional bugs), give them the axe report with the exact fix, and shift-left by agreeing on accessible patterns early. Make the right way the easy way — reusable accessible components.

**Q15. What ARIA basics should every QA engineer know?**
> ARIA adds semantics where native HTML can't — roles (what it is), states (checked/expanded), and properties (labelledby/describedby). First rule: prefer native HTML elements over ARIA. Misused ARIA is worse than none — e.g., a `role="button"` on a div that isn't keyboard-operable actively misleads screen-reader users.

---

## Part 4 — AI-Augmented QA (evaluation & practical)

**Q16. How do you measure if AI actually improved your QA process?**
> Before/after metrics: authoring time per test, coverage achieved, defect detection effectiveness (via mutation/seeded-defect testing), and reviewer effort to validate AI output. If AI generates volume but engineers spend as long reviewing as they'd have spent writing, it's not a win. I measure net effort saved *and* quality retained.
> *Tie-in:* "Domino's agents: ~40% authoring-effort reduction while maintaining coverage."

**Q17. How do you use AI for synthetic test data responsibly?**
> Generate realistic-but-fake data covering edge cases and volume, never derived from real PII/PHI. Validate the data matches schema/constraints, seed it via API for isolation, and clean up after. In regulated contexts (healthcare) this is also a compliance win — realistic data without privacy risk.

**Q18. Give a concrete example where AI QA helped find something humans missed.**
> Frame around breadth/edge-case generation: "AI-generated exploratory scenarios surfaced boundary and negative combinations a time-pressed engineer might skip — unusual input permutations across locales. A human then validated and promoted the valuable ones. AI's strength is breadth and speed; the human provides judgement."

**Q19. What's your process for validating AI-generated test cases before they enter the suite?**
> Mandatory human-in-the-loop review: check correctness against acceptance criteria, remove redundant/trivial cases, confirm assertions are meaningful (not just "page loads"), and verify maintainability. Only reviewed, effective cases get committed. AI drafts; engineers own what ships.

---

## Part 5 — Situational / Role-Play

**Q20. You join a team with zero automation and low morale about quality. First 90 days?**
> **Days 1–30:** Listen and assess — current process, pain points, biggest risk areas, team skills; build relationships. **31–60:** Quick win — a small, high-value automation pilot on the top regression path wired into CI to show ROI and rebuild confidence. **61–90:** Establish standards, a maintainable framework, and metrics; start mentoring and grow coverage incrementally. Lead with listening and quick wins, not a big-bang rewrite.

**Q21. A developer keeps merging code that breaks tests and ignores CI failures. What do you do?**
> First understand why — are tests flaky/slow/untrusted, or is it discipline? If the tests are unreliable, fix that (my problem). If they're trustworthy, make failures visible and blocking (required green CI to merge), have a direct respectful conversation about impact, and agree team norms. Escalate only if it persists. Fix the system before blaming the person.

**Q22. Leadership wants to cut the QA team and "let AI handle testing." How do you respond?**
> Data and nuance, not defensiveness: AI accelerates parts of QA (authoring, data, triage) but can't own risk judgement, strategy, or validating its own output. I'd show where AI adds leverage and where human quality ownership is essential, and propose an AI-augmented model that increases output per engineer — which is exactly what I built at Domino's. Reframe from "replace" to "amplify".

**Q23. Two teams in different timezones disagree on release readiness. You own sign-off. Go.**
> Get both perspectives with data — what's the actual risk each side sees? Anchor the decision on objective criteria (open critical defects, coverage of critical journeys, quality gates), not opinion. Facilitate a shared go/no-go call, document the decision and rationale, and own it. Consistent, evidence-based criteria defuse most cross-team disputes.
> *Tie-in:* "I coordinated QA across ANZ/APAC/EU regions at Domino's — timezone-spanning sign-offs were routine."

**Q24. You have budget for one new tool this year. How do you choose?**
> Start from the biggest quality pain, not the shiniest tool. Define the problem and success criteria, evaluate options against team skills, integration cost, maintenance, and ROI, run a time-boxed proof of concept, and decide with data. A tool the team won't adopt is wasted budget.

**Q25. A stakeholder asks for a feature to ship untested to hit a date. How do you handle it?**
> I don't just say no. I quantify the risk (what could break, user/business impact), offer a risk-based minimum test scope that fits the timeline, and make the trade-off decision explicit and documented — it's a business call, but an informed one. If they still choose to ship, I've done my job: transparency and a safety net, not a blocker.

---

## Part 6 — Culture, Motivation & Fit (Behavioural)

**Q26. What motivates you in your work?**
> "Building quality systems that scale and seeing measurable impact — like taking test authoring down 40% with AI, or standing up a framework that unblocks 30+ markets. I'm energised by solving hard problems early (shift-left), growing engineers, and being at the front edge of change like AI in QA."

**Q27. How do you handle working across cultures and distributed teams?**
> *(STAR)* **S:** Led 10 engineers across three geographies at Solve.Care and coordinated QA across ANZ/APAC/EU at Domino's. **T:** Keep quality and communication consistent across cultures and timezones. **A:** I standardised methodology and documentation so expectations were unambiguous, used async-friendly written communication, respected timezone overlap for key syncs, and adapted my style to each team. **R:** Consistent quality output and on-time delivery across distributed teams."

**Q28. What kind of team environment do you do your best work in?**
> "Collaborative, quality-owned-by-everyone (not thrown over the wall to QA), with fast feedback loops and psychological safety to raise risks early. I thrive where quality is a shared engineering value and where there's appetite to innovate — like adopting AI responsibly."

**Q29. How do you keep your team motivated and engaged?**
> Clear goals and ownership, remove blockers fast, recognise good work, invest in their growth (training, stretch assignments), and shield them from thrash. I lead by example and standards. My mentoring at Quinta and team leadership at Solve.Care were built on giving people ownership with support.

**Q30. Where do you want to be in 3–5 years?**
> Forward-looking and aligned to the role: "Deepening as a quality engineering leader — driving strategy, scaling AI-augmented QA responsibly across an organisation, and growing high-performing distributed teams. I want to be shaping *how* quality is done, not just doing it — and this role is a strong step toward that."

---

## Part 7 — Rapid-Fire Vol. 2 (know these cold)

- **Flaky test?** A test that passes/fails without code change — usually timing, state, or environment.
- **Test pyramid vs ice-cream cone?** Pyramid = many unit, some API, few UI (healthy). Ice-cream cone = mostly UI/manual (anti-pattern).
- **Mock vs stub vs spy?** Stub returns canned data; mock verifies interactions; spy wraps a real object and records calls.
- **Positive vs negative testing?** Valid inputs (works) vs invalid inputs (fails gracefully).
- **Test case vs test scenario?** Scenario = what to test (high level); case = detailed steps + expected result.
- **Alpha vs beta testing?** Alpha = internal, pre-release; beta = real users, limited release.
- **Static vs dynamic testing?** Static = review without running (code review, requirements); dynamic = executing the software.
- **Equivalence partitioning vs boundary value?** EP groups equivalent inputs; BVA tests edges of those groups.
- **Idempotent vs safe HTTP method?** Safe = no state change (GET); idempotent = same result on repeat (GET/PUT/DELETE).
- **429 / 500 / 503?** Too Many Requests / Internal Server Error / Service Unavailable.
- **CI vs CD vs CD?** Continuous Integration / Delivery (deployable) / Deployment (auto to prod).
- **Contract test vs integration test?** Contract verifies the agreed interface; integration verifies components actually work together.

---

*Drill routine: 5 technical + 3 behavioural + all rapid-fire per session, out loud and timed. Log fumbles; revisit before every round.*
