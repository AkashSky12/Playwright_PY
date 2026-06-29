# Behavioral + Scenario Q&A (Senior SDET, 10+ yrs)

Use STAR: Situation, Task, Action, Result. Keep ~90 sec each.

## Questions
1. Tell me about yourself (60 sec pitch).
2. Hardest bug you found?
3. Flaky test crisis — how solved?
4. Disagreement with a dev?
5. Tight deadline, low coverage — what do you cut?
6. Mentored juniors?
7. Improved a slow pipeline?
8. Tested with poor/no requirements?
9. Production escape — what changed?
10. Chose what NOT to automate?
11. Migrated frameworks — why & how?
12. Influenced quality culture?

## Sample STAR answers
**1. Pitch:** "10+ yrs SDET. Built Java-Selenium and Python-Playwright frameworks, API + Appium, CI on Jenkins/GH Actions. Cut regression from 4h to 40m, flaky <1%. Mentor 3 juniors. Now bringing AI/MCP into test gen."
**2. Bug:** intermittent payment double-charge -> race condition; reproduced via parallel API, logged trace, fixed retry logic; saved revenue.
**3. Flaky:** 15% flaky blocking merges -> added explicit waits, ThreadLocal driver, isolated data, retry+quarantine; dropped to <1%.
**4. Disagree:** dev said "edge case won't happen"; I showed data + risk; agreed to guard + test; no escape.
**5. Deadline:** risk-based — smoke + critical paths automated, defer cosmetic; communicate residual risk.
**6. Mentor:** weekly POM/CI reviews; juniors shipped tests independently in a month.
**7. Pipeline:** parallel + sharding + headless cut 4h->40m; reports on PR.
**8. No reqs:** explored, wrote ACs, confirmed with PO, built tests; reduced ambiguity.
**9. Escape:** root cause -> add missing layer + monitoring; zero repeat.
**10. Not automate:** unstable UI/one-off; kept manual exploratory; saved maintenance.
**11. Migrate:** Selenium->Playwright for auto-wait/speed; piloted, trained team, halved flaky.
**12. Culture:** shift-left, ACs in refinement, dev-written tests; defect leakage down 30%.
