# Pipelines (Jenkins & Cloud) — Senior SDET Q&A

## Questions
1. What is CI/CD?
2. Jenkins pipeline: declarative vs scripted?
3. Stages a test pipeline needs?
4. Jenkinsfile structure?
5. Trigger on PR/push/schedule?
6. Parallel & matrix builds?
7. Secrets/credentials handling?
8. Artifacts & reports?
9. GitHub Actions workflow basics?
10. Nightly vs PR test split?
11. Flaky test gating?
12. Quality gates (coverage/sonar)?
13. Dockerized runners?
14. Notifications?
15. Pipeline as code best practices?

## Answers
**1. CI/CD:** integrate+test on every change; deliver/deploy automatically.

**2. Declarative vs scripted:** declarative = structured `pipeline{}`, easier; scripted = Groovy flexibility.

**3. Stages:** checkout -> build -> unit -> install browsers -> integration/UI -> API -> report -> deploy.

**4. Jenkinsfile:** agent, stages, steps, post (always/failure), env, options.

**5. Triggers:** webhook on PR/push, cron nightly, manual.

**6. Parallel/matrix:** run browsers/shards in parallel; matrix per OS/browser.

**7. Secrets:** credentials store/withCredentials; vault; never plaintext.

**8. Artifacts:** archive reports/screenshots/trace; publish HTML/JUnit.

**9. GH Actions:** yaml jobs/steps, on: push/pr, marketplace actions, matrix.

**10. Split:** fast smoke on PR; full regression nightly.

**11. Flaky gating:** quarantine, retry, track; don't merge on known flaky.

**12. Quality gates:** coverage threshold, Sonar pass to merge.

**13. Docker runners:** consistent env; PW/Selenium images.

**14. Notify:** Slack/email on fail; status checks.

**15. Best practice:** pipeline-as-code, idempotent, fast, parallel, fail fast, visible reports.
