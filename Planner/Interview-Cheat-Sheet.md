# Interview Day — One-Page Cheat Sheet

Skim this the morning of the interview. Everything else is in the [full prep kit](Interview-Prep-INDEX.md).

---

## 30-Second Pitch (memorise)
> "Senior quality engineering leader, 10+ years building automation frameworks from zero. At Domino's I pioneered GenAI-powered QA agents — cutting test-authoring effort ~40% — and architected a Playwright framework serving 30+ European storefronts with built-in accessibility and CI quality gates. Before that I led a 10-person QA team across three geographies at Solve.Care on a blockchain healthcare platform, and built hybrid web/mobile frameworks for enterprise clients like Siemens. I build quality systems that scale — and I'm bringing AI into QA responsibly."

---

## Key Numbers (have these ready)
| Fact | Number |
|------|--------|
| Years of experience | 10+ |
| GenAI test-authoring effort reduction | ~40% per sprint |
| European storefronts (Playwright framework) | 30+ |
| Markets covered (GenAI QA agents) | 11 |
| Customer-facing platforms (ANZ/APAC/EU) | 12+ |
| Team led (Solve.Care) | 10 engineers, 3 geographies |
| Frameworks built from zero | 3 (Domino's, Solve.Care, Quinta) |
| Awards | Siemens Client Appreciation (2020) + 3 internal |

---

## Your 10 STAR Stories (one-line triggers → full versions across the Vols)
1. **Biggest achievement** — GenAI QA agents from zero, ~40% authoring cut. *(Domino's)*
2. **Tight deadline** — Siemens compressed project, owned CI/CD + sign-off → award. *(Quinta)*
3. **Led a team through difficulty** — 10 engineers, 3 geographies, standardised methodology. *(Solve.Care)*
4. **Influenced without authority** — proved GenAI ROI, won stakeholder buy-in. *(Domino's)*
5. **Process improvement** — automated TestRail/Jira reporting, real-time visibility. *(Solve.Care)*
6. **Complex technical problem** — config-driven framework scaling to 30+ markets. *(Domino's)*
7. **Learned something fast** — self-taught prompt engineering → production AI agents. *(Domino's)*
8. **Mentoring** — trained in-house + offshore peers, cut ramp-up time. *(Quinta)*
9. **Ownership beyond role** — took full CI/CD + release sign-off on Siemens project.
10. **Failure/learning** — early brittle UI suite → refactored to POM + API-layer coverage.

*STAR = Situation, Task, Action, Result. Lead with the result if pressed for time.*

---

## Technical One-Liners (rapid recall)
- **Playwright > Selenium?** Auto-waiting (less flaky), one API across browsers, contexts for fast parallel, built-in mocking + trace viewer.
- **Locator priority:** role/label/test-id > CSS > XPath. Never inline — keep in page objects.
- **Flaky test fix:** web-first assertions (no sleeps), isolate data, mock unstable deps, stabilise env; retries = safety net, not a fix.
- **Test pyramid:** many unit, some API, few UI. Push coverage to the lowest reliable layer.
- **What to automate:** repetitive, frequent, stable, high-risk, data-driven. Not: one-offs, rapidly changing UI, UX judgement.
- **Severity vs priority:** technical impact vs business urgency.
- **Smoke vs sanity:** build stability (wide/shallow) vs targeted post-change check (narrow/deep).
- **Contract testing:** verifies consumer/provider agree on the API — catches breaking changes without full integration.
- **WCAG POUR:** Perceivable, Operable, Understandable, Robust. AA = compliance target. axe catches ~30–40%; rest needs manual/screen-reader.
- **CI/CD gate:** tests run on every PR/release branch; failing job blocks merge = quality gate.
- **WHERE vs HAVING:** before vs after aggregation. **INNER vs LEFT JOIN:** matches only vs all-left + matched-right.
- **Merge vs rebase:** preserve history (shared) vs linear history (local only). Never rebase pushed commits.
- **GenAI risks:** hallucinated tests, PII/PHI leakage, over-reliance → human-in-the-loop + grounded prompts + approved models.

---

## HTTP Status Codes
`200` OK · `201` Created · `204` No Content · `400` Bad Request · `401` Unauthenticated · `403` Forbidden · `404` Not Found · `429` Too Many Requests · `500` Server Error · `503` Unavailable

---

## Behavioural Framing Rules
- Use **STAR**; quantify the Result.
- Own failures honestly → focus on the **learning + change made**.
- Never criticise past employers.
- Push back with **data + a constructive alternative**, then commit.
- Lead answers with **user/business impact**, not activity.

---

## 5 Smart Questions to Ask Them
1. How is quality/automation ownership structured here?
2. What's the current test automation + CI/CD maturity?
3. How is the team exploring AI in the QA workflow?
4. Biggest quality challenges right now?
5. What does success look like in the first 90 days?

---

## Final Mindset
Breathe. You have a decade of real, quantified wins behind every answer. Be specific, be calm, tie everything to a real project. You've prepared for this.
