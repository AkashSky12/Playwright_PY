# AI / MCP — Interview Questions & Answers (Senior SDET)

## Questions
1. What is an LLM and a token?
2. What is prompt engineering?
3. Temperature/context window?
4. What is RAG?
5. Hallucination — how to mitigate?
6. AI in your test pipeline?
7. MCP in one line?
8. MCP client vs server?
9. Playwright MCP for test gen?
10. Risks of AI tests in CI?
11. How review AI code?
12. Cost/latency of AI in CI?
13. Self-healing tests trade-offs?
14. Data privacy with AI tools?
15. Future of SDET with AI?

## Answers
**1. LLM/token:** model predicting text; token = word piece, billing/limit unit.
**2. Prompt eng:** craft clear context+examples for good output.
**3. Temp/context:** temp = randomness; context window = tokens model can see.
**4. RAG:** retrieve docs -> feed model -> grounded answers, fewer hallucinations.
**5. Hallucination:** ground with data, review, tests, low temp.
**6. Pipeline:** gen tests, triage failures, summarize reports; gated by human/CI.
**7. MCP:** standard for AI to use external tools/data.
**8. Client/server:** client=AI app; server=exposes tools.
**9. PW MCP:** AI browses live app, generates reliable tests.
**10. Risks:** flaky/wrong tests, cost, secrets — review + sandbox.
**11. Review:** run, lint, verify locators/asserts, no secrets.
**12. Cost/latency:** keep AI offline-of-critical-path; cache; selective.
**13. Self-heal:** less maintenance vs hidden wrong fixes — log+review.
**14. Privacy:** no prod data/secrets, approved tools only.
**15. Future:** SDET shifts to strategy, AI-tool orchestration, review; more leverage.
