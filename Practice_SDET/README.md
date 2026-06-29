# 🎯 SDET in 2 Weeks — The Brutal, Practical Plan

You have 14 days. I will never see you again. By the end, you must be **functional** — able to walk into an SDET job and write real automated tests. Not perfect. Functional. That alone beats 70% of people who "studied for months" but never built anything.

## The Rules
1. **Do, don't read.** Type every exercise. No copy-paste. Muscle memory > understanding for now.
2. **Green is the goal.** A test that runs and passes/fails on purpose beats theory you forgot.
3. **One folder, one stack at a time.** Don't jump around.
4. **If stuck 15 min, move on.** Mark it, come back. Momentum wins.

## What to LEARN FIRST (in this exact order)
| Priority | Stack | Why |
|----------|-------|-----|
| 1 | **Python** | Everything else uses it. Lists, dicts, functions, classes, exceptions. |
| 2 | **Pytest** | The test runner every job uses. Fixtures, asserts, parametrize. |
| 3 | **Playwright** | UI automation, the #1 hireable skill right now. |
| 4 | **API testing** | requests + pytest. Easiest to learn, huge interview value. |
| 5 | **Appium** | Mobile. Learn last, lighter touch. |

## What to COMPLETELY IGNORE (for now)
- ❌ Async/await deep internals, metaclasses, decorators (beyond `@pytest.fixture`)
- ❌ Selenium (Playwright replaces it; only skim if a job demands it)
- ❌ BDD/Cucumber/Behave (nice-to-have, not core)
- ❌ Docker/Kubernetes/Jenkins setup mastery (know *what* CI/CD is, that's enough)
- ❌ Performance/load testing, security testing
- ❌ Design patterns theory — you'll learn Page Object Model by doing it
- ❌ Building your own frameworks from scratch

## The 14-Day Schedule
| Days | Focus | Folder |
|------|-------|--------|
| 1–3 | Python + Pytest fundamentals | `Python/` |
| 4–7 | Playwright UI automation | `Playwright/` |
| 8–10 | API testing | `API/` |
| 11–12 | Appium mobile | `Appium/` |
| 13–14 | Build 1 combined mini-project + interview prep | all |

## Daily Format (every day)
- 30 min theory (read the `01_theory.md` in the folder)
- 3 hrs exercises (do `02_exercises.md`)
- 30 min: re-do yesterday's hardest exercise from memory

## Setup (do this once, day 1)
```bash
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install pytest playwright requests Appium-Python-Client
playwright install
```

## Interview Sound-Bites (memorize day 13)
- "I write tests in Python with pytest, fixtures for setup, parametrize for data-driven."
- "UI automation in Playwright using Page Object Model + auto-waiting locators."
- "API tests with requests, validate status codes, schema, and data."
- "Mobile via Appium with the W3C driver, find by accessibility id."
- "Tests run in CI on every PR; fail fast, report results."

Now go. `Python/01_theory.md` first.
