# Manual Testing (Experience-based) — Senior SDET Q&A

## Questions
1. STLC phases?
2. Test plan vs test strategy?
3. Test case vs test scenario?
4. Severity vs priority?
5. Smoke vs sanity vs regression?
6. Functional vs non-functional?
7. Bug life cycle?
8. Boundary value & equivalence partition?
9. Entry/exit criteria?
10. What to automate vs not?
11. Risk-based testing?
12. Root cause analysis example?
13. Handling tight deadlines?
14. Defect leakage & metrics?
15. Agile/scrum role of QA?

## Answers
**1. STLC:** requirement -> plan -> design -> env -> execution -> closure.

**2. Plan vs strategy:** plan = project-specific; strategy = org-level approach.

**3. Case vs scenario:** scenario = what to test; case = detailed steps/data/expected.

**4. Severity vs priority:** severity = impact; priority = urgency to fix. High sev low pri possible.

**5. Smoke/sanity/regression:** smoke build ok; sanity quick targeted; regression full impact.

**6. Func vs non-func:** behavior vs perf/security/usability.

**7. Bug cycle:** new->assigned->open->fixed->retest->closed/reopen.

**8. BVA/EP:** test edges + one per class; reduce cases, max coverage.

**9. Entry/exit:** ready to start / done criteria (pass %, no critical bugs).

**10. Automate:** stable, repetitive, high-value, regression. Skip: exploratory, one-off, ever-changing UI.

**11. Risk-based:** test highest risk/impact first under time limits.

**12. RCA:** 5-whys; example: flaky login -> timing -> added wait -> fixed.

**13. Deadlines:** prioritize critical paths, smoke, automate, communicate risk.

**14. Leakage/metrics:** escaped defects/total; pass rate, coverage, MTTR.

**15. Agile QA:** in-sprint testing, refine ACs, automate, demo, shift-left.
