# AI for Testing — Learn + Q&A (Senior SDET)

## Teach yourself (30 min)
AI in testing = using LLMs/ML to write, maintain, and analyze tests faster.
- **LLMs (ChatGPT/Copilot):** generate test cases, page objects, data, assertions.
- **Self-healing locators:** AI updates broken selectors automatically.
- **Test generation:** describe a flow -> AI writes Playwright/Selenium code.
- **Failure triage:** AI clusters failures, suggests root cause.
- **Visual AI:** Applitools detects UI diffs intelligently.
- **Prompting:** give context (page HTML, ACs), ask for tests, review output. Never trust blindly.
- **Risks:** hallucination, flaky AI code, data privacy — always human-review.

## Questions
1. How do you use AI in your testing?
2. AI test-case generation pros/cons?
3. Self-healing locators?
4. AI for flaky/triage?
5. Visual AI testing?
6. Prompt engineering for tests?
7. Risks of AI-generated tests?
8. Copilot in framework dev?
9. Data privacy concerns?
10. Will AI replace SDETs?

## Answers
**1. Use:** generate skeletons, page objects, test data; triage failures; speed up reviews. Human validates.
**2. Gen pros/cons:** fast coverage; cons: hallucinated locators, weak edge cases — review required.
**3. Self-healing:** AI tools pick alt locators when DOM changes, cut maintenance.
**4. Triage:** cluster failures, flag flaky, suggest cause from logs/traces.
**5. Visual AI:** smart screenshot diff ignoring noise (Applitools), catch UI bugs.
**6. Prompting:** supply HTML/ACs/examples; ask specific; iterate.
**7. Risks:** wrong code, false confidence, secrets leak; mitigate with review+CI.
**8. Copilot:** autocompletes POM, asserts, boilerplate; speeds dev.
**9. Privacy:** don't paste prod data/secrets; use approved tools.
**10. Replace:** no — augments; judgment/strategy/design stay human.
