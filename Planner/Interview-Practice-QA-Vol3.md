# Interview Practice — Question Bank Vol. 3 (Domain, Mobile, Agile & Behavioural Depth)

Third set of drill questions with model answers. No overlap with [Interview-Practice-QA.md](Interview-Practice-QA.md) or [Interview-Practice-QA-Vol2.md](Interview-Practice-QA-Vol2.md). Focus: domain-specific expertise, mobile/BDD, Agile process, and deeper behavioural STAR scenarios. Behavioural = **STAR** (Situation, Task, Action, Result).

---

## Part 1 — Domain-Specific QA

**Q1. What's unique about testing a global food-tech platform across 30+ markets?**
> Localisation (language, currency, address/phone formats, right-to-left where relevant), regional payment methods and tax rules, market-specific menus/promotions, timezone handling for order scheduling, legal/accessibility compliance per region, and performance across varied network conditions. The challenge is scaling one framework to many configurations without duplicating code.
> *Tie-in:* "At Domino's I solved this with a config-driven Playwright framework so each of the 30+ European storefronts was largely configuration, not new test code."

**Q2. What did testing a blockchain healthcare platform involve?**
> Two distinct disciplines: (1) **Blockchain/API side** — smart-contract and API contract testing, verifying transactions, immutability, idempotency, and correct state on-chain vs off-chain. (2) **Healthcare side** — device interoperability and clinical data validation (BMI, heart rate, ECG) against regulatory quality standards on a live patient-facing system, where data integrity is safety-critical.
> *Tie-in:* "This was my core work at Solve.Care."

**Q3. How do you test a smart contract / blockchain API?**
> Validate transaction inputs/outputs, confirm state changes persist correctly, test idempotency (a replayed transaction shouldn't double-apply), verify gas/error handling, and contract-test the API boundary so consumer and provider stay in sync. Because blockchain writes are immutable, negative and boundary testing before commit is critical — you can't just "delete and retry".

**Q4. Healthcare/regulated software adds what testing considerations?**
> Traceability (every requirement mapped to a test — full RTM), data integrity and audit trails, privacy/compliance (PHI handling), rigorous documentation, and validation against clinical/regulatory standards. Defects can have patient-safety impact, so sign-off is formal and evidence-backed.
> *Tie-in:* "Full requirement-to-test traceability was standard on the Solve.Care patient-facing platform."

**Q5. What's different about game testing vs enterprise software testing?**
> Games are heavily experiential — lots of exploratory testing for gameplay, UI, and platform-compatibility issues that scripted cases miss. Multiple platforms/devices, tight launch windows, and severity-based triage of gameplay-breaking vs cosmetic defects. Enterprise is more requirement-driven and automatable.
> *Tie-in:* "At Pole To Win I ran regression, smoke, and exploratory cycles across platforms with severity-based triage."

**Q6. How do you approach exploratory testing systematically?**
> Session-based test management: time-boxed sessions with a charter (what area, what risk), take notes on what I explored and found, and use heuristics (e.g., boundaries, interruptions, error paths, CRUD). It's structured curiosity — I document coverage so it's repeatable and reportable, not random clicking.

---

## Part 2 — Mobile (Appium) & BDD

**Q7. How does mobile automation with Appium differ from web?**
> Appium uses the WebDriver protocol but drives native/hybrid apps via platform drivers (UiAutomator2 for Android, XCUITest for iOS). Differences: desired/capabilities setup, device/emulator management, mobile-specific locators (accessibility id, resource-id, predicate strings), gestures (swipe, tap, scroll), handling app state/permissions, and real-device labs for fragmentation.
> *Tie-in:* "At Quinta I built a hybrid Selenium + Appium framework covering web, Android, and iOS."

**Q8. How do you handle device fragmentation?**
> Prioritise by real user analytics — cover the OS versions and devices your users actually use, not everything. Use a device cloud for breadth, emulators for fast feedback, and a small real-device set for critical smoke. Keep locators resilient across screen sizes.

**Q9. Explain BDD and its value. Show a Gherkin example.**
> BDD expresses behaviour in business-readable Given/When/Then, creating shared understanding between product, dev, and QA and living documentation. Value: collaboration and traceability from requirement to test.
> ```gherkin
> Feature: Checkout
>   Scenario: Successful order with valid card
>     Given a customer has a pizza in their cart
>     When they pay with a valid card
>     Then the order is confirmed
>     And a confirmation email is sent
> ```
> Caveat: BDD's real value is the *conversation*; without product involvement it's just extra syntax over automation.

**Q10. When would you NOT use BDD?**
> When there's no product/business stakeholder engaging with the scenarios — then Gherkin adds maintenance overhead with no collaboration benefit. Also for low-level technical/API tests where plain code is clearer. Use it where behaviour needs shared, business-readable understanding.

---

## Part 3 — Agile Process & Ways of Working

**Q11. What is QA's role in each Scrum ceremony?**
> - **Planning:** clarify acceptance criteria, estimate test effort, flag testability risks.
> - **Grooming/refinement:** define acceptance criteria and DoD, surface edge cases early (shift-left).
> - **Daily standup:** raise blockers, coordinate on what's ready to test.
> - **Review:** validate demoed work against acceptance criteria.
> - **Retro:** propose quality/process improvements.
> *Tie-in:* "I led requirement elicitation in grooming at Solve.Care and facilitated ceremonies as Scrum Master at Quinta."

**Q12. How do you handle testing in a two-week sprint without becoming the bottleneck?**
> Shift-left: get involved at grooming, automate in parallel with development (not after), keep a fast CI feedback loop, and use a right-sized test pyramid so most checks are fast. Prioritise risk-based testing within the sprint and avoid a "mini-waterfall" where all testing piles up at the end.

**Q13. What's your Definition of Done from a QA perspective?**
> Code reviewed and merged, unit + relevant automated tests written and passing in CI, acceptance criteria met and verified, no open critical/high defects, accessibility checks passed where applicable, and documentation/traceability updated. Done means shippable, not "dev-complete".

**Q14. How do you estimate QA effort?**
> Based on complexity, risk, test-design effort, automation vs manual split, environment/data setup, and regression impact. I estimate collaboratively with the team (planning poker) and account for the fact that new automation costs more up front but pays back in regression cycles.

**Q15. As a Scrum Master, how did you improve delivery cadence?**
> *(STAR)* **S:** Four concurrent sprints at Quinta with uneven delivery. **T:** Improve cadence and on-time releases. **A:** I facilitated disciplined ceremonies, removed impediments quickly, kept the backlog refined and ready, and made blockers visible early. **R:** Improved delivery cadence and on-time release rates across concurrent projects."

---

## Part 4 — Technical Depth (fresh topics)

**Q16. How does Git branching work in your teams, and how do you handle merge conflicts?**
> Feature branches off main, PRs with required reviews and green CI before merge, and small frequent commits. Conflicts: pull/rebase early to stay current, resolve locally by understanding both changes (not blindly picking), re-run tests, then push. I enforced version-control standards and PR-triggered CI at Domino's and Quinta.

**Q17. What goes into a good bug report?**
> Clear title, environment/build, exact reproduction steps, expected vs actual result, severity/priority, evidence (screenshot/video/logs/trace), and frequency. A good report lets a developer reproduce it in minutes without asking follow-ups — that's the bar.

**Q18. How do you decide test coverage is "enough"?**
> Coverage is risk-driven, not a single number. Critical user journeys and high-risk areas get deep coverage; low-risk areas get lighter. I look at requirement coverage, code coverage as a signal (not a target), defect escape rate, and business risk. 100% is neither achievable nor economical — I optimise for risk reduction per test.

**Q19. What's your reporting stack and why does it matter?**
> Automated reports (Allure/Extent/HTML) surfaced in CI, with results pushed into TestRail (test management) and Jira (defects). It matters because stakeholders need real-time, trustworthy quality visibility without asking QA to compile it manually.
> *Tie-in:* "At Solve.Care I built automated reporting into TestRail and Jira, giving business stakeholders real-time visibility and eliminating manual reporting effort."

**Q20. How do you test error handling and resilience?**
> Deliberately induce failures: invalid inputs, network drops/timeouts, service unavailability, and boundary conditions. Verify the system fails gracefully — clear user messaging, no data corruption, correct retries/rollbacks, and no leaked internal errors. Negative testing is where real robustness shows.

---

## Part 5 — Behavioural Depth (STAR)

**Q21. Tell me about the most complex technical problem you've solved.**
> *(STAR)* **S:** Domino's needed scalable regression coverage across 30+ European storefronts, each with locale/config differences, plus rising manual authoring cost. **T:** Deliver both scale and speed. **A:** I architected a config-driven Playwright framework (shared flows, per-market config, parallel CI) and pioneered GenAI agents to auto-generate test cases and synthetic data. **R:** ~40% less authoring effort per sprint, scalable regression across all markets, and accessibility violations tracked as first-class CI defects."

**Q22. Describe a time you had to learn something new quickly.**
> *(STAR)* **S:** GenAI for QA was new territory with no established playbook. **T:** Build production QA agents from zero. **A:** I self-studied prompt engineering and LLM behaviour, ran rapid proof-of-concept experiments, iterated on prompts, and built a validation process. **R:** Shipped a production GenAI QA infrastructure that cut authoring effort ~40% — from zero knowledge to production impact."

**Q23. Tell me about a time you improved a process, not just executed it.**
> *(STAR)* **S:** Manual test reporting at Solve.Care was slow and gave stakeholders stale visibility. **T:** Give real-time quality insight. **A:** I built automated reporting pipelines integrated with TestRail and Jira. **R:** Eliminated manual reporting effort and delivered real-time quality visibility to business stakeholders — a durable process improvement, not a one-off fix."

**Q24. Describe a time you received difficult feedback.**
> Framework: own it without defensiveness. "I was told my early framework was over-indexed on slow UI tests. Instead of defending it, I dug in, learned the test-pyramid rationale, refactored coverage toward the API layer, and cut flakiness and runtime. I now actively seek feedback because that one reshaped how I design frameworks."

**Q25. Tell me about a time you had to say no or push back.**
> Framework: "A stakeholder wanted to skip regression to hit a date. I said no to skipping entirely, but yes to a risk-based subset — I explained the escape-rate risk with data and offered a safe compromise. Pushing back with a constructive alternative, backed by data, kept both quality and the timeline intact."

**Q26. Give an example of going above and beyond.**
> *(STAR — Siemens)* **S:** A high-complexity Siemens project on a compressed deadline at Quinta. **T:** Own delivery quality end to end. **A:** I took full ownership of the CI/CD pipeline, release quality gates, and post-launch sign-off — beyond my defined QA scope. **R:** Delivered on time at quality, and Siemens personally recognised me with a Client Appreciation Award (2020)."

**Q27. Describe managing competing priorities across teams/regions.**
> *(STAR)* **S:** I owned QA coordination for 12+ Domino's platforms across ANZ, APAC, and EU. **T:** Ensure consistent quality despite competing release schedules and timezones. **A:** I aligned QA milestones to each business release, prioritised by risk and impact, and coordinated across product and engineering. **R:** Seamless multi-region deployments with consistent user-experience standards."

**Q28. Tell me about a time you mentored someone to success.**
> *(STAR)* **S:** New and offshore QA peers at Quinta had long ramp-up times. **T:** Get them productive on the automation framework faster. **A:** I ran structured training on the framework and testing standards and paired with them on real work. **R:** Reduced ramp-up time and standardised quality output across distributed project teams."

**Q29. Describe a time a project didn't go as planned.**
> Be honest and learning-focused. Framework: "An early automation effort became high-maintenance because of brittle locators and poor test isolation. Tests broke on every UI change and the team lost trust. I paused, refactored to a proper POM with resilient locators and isolated data, and re-earned trust. The lesson — maintainability is a first-class design goal, not an afterthought — shaped every framework I've built since."

**Q30. Why should we hire you for this role?**
> "Ten-plus years building automation frameworks from zero, proven leadership of distributed teams, and — critically — I'm already delivering measurable results with GenAI in QA, which is where the industry is heading. I combine deep hands-on technical skill (Playwright, Selenium, API, CI/CD, accessibility) with the strategy and stakeholder communication a senior role needs. I don't just execute testing — I build quality systems that scale." *(Then tie to the company's specific challenges you researched.)*

---

## Part 6 — Reverse & Curveball Questions

- **"What's your biggest weakness?"** → A real, non-fatal one + how you actively manage it. E.g., "I used to over-invest in perfect automation coverage; I've learned to prioritise ruthlessly by risk and ship value faster."
- **"How do you handle stress / tight deadlines?"** → Prioritise by risk, communicate early and transparently, and stay calm with data-driven decisions. Cite the Siemens deadline.
- **"What would your team say about you?"** → Supportive, standards-driven, and someone who removes blockers and grows people. Back it with the mentoring/training examples.
- **"Sell me on automating a feature that's changing weekly."** → I'd likely NOT fully automate it yet — unstable UI = high maintenance. Cover it with API/unit tests and exploratory checks until it stabilises. (Tests your judgement, not eagerness.)
- **"What questions do you have for us?"** → Always have 3–5 ready (see [Interview-Practice-QA.md](Interview-Practice-QA.md) Part 8). Never say "none".

---

*Drill routine: 5 technical + 3 behavioural per session, out loud and timed. After each mock, log fumbles and revisit before the real round.*
