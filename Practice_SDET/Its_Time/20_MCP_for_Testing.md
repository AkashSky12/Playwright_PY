# MCP for Testing — Learn + Q&A (Senior SDET)

## Teach yourself (30 min)
**MCP (Model Context Protocol):** open standard so AI agents connect to tools/data via a common interface — like USB-C for AI. An MCP *server* exposes tools; an AI *client* calls them.
- **Why testers care:** a Playwright MCP server lets AI drive a real browser, read the page, click, and write tests from live context.
- **Pieces:** client (Copilot/Claude), server (tools), transport (stdio/HTTP), tools (functions), resources (data).
- **Example servers:** Playwright MCP (browse/automate), GitHub MCP (issues/PRs), DB MCP (query). 
- **Use cases:** AI explores app via Playwright MCP -> auto-generate tests; query DB to verify; create bug issues automatically.
- **Setup:** install server, register in client config, AI calls tools. Security: scope tools, no prod secrets.

## Questions
1. What is MCP?
2. Client vs server vs tools?
3. How MCP helps testing?
4. Playwright MCP use?
5. Transports?
6. Security concerns?
7. MCP vs plain API?
8. Build a test MCP server?
9. Real workflow example?
10. Limitations?

## Answers
**1. MCP:** standard protocol connecting AI to external tools/data uniformly.
**2. Pieces:** client = AI app; server = exposes tools/resources; tools = callable functions.
**3. Helps:** AI gets live context (browser, DB, repo) to generate/run tests.
**4. PW MCP:** AI navigates/inspects real page, writes accurate locators/tests.
**5. Transports:** stdio (local) / HTTP+SSE (remote).
**6. Security:** least-privilege tools, no prod creds, audit calls.
**7. vs API:** standardized, discoverable, agent-friendly; less custom glue.
**8. Build:** expose tools (e.g., run_test, query_db) via MCP SDK.
**9. Workflow:** AI uses PW MCP to crawl -> drafts tests -> GitHub MCP files PR.
**10. Limits:** maturity, security, needs human review.
