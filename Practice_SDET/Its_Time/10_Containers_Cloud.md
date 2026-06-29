# Containers & Cloud — Senior SDET Q&A

## Questions
1. What is Docker? image vs container?
2. Dockerfile basics?
3. docker-compose use in tests?
4. Selenium/Playwright in Docker?
5. Volumes & networks?
6. Kubernetes basics for testers?
7. Why containerize test suites?
8. Cloud test grids (BrowserStack)?
9. Test data/env in cloud?
10. Secrets management?
11. Scaling parallel tests?
12. Ephemeral environments?
13. Cost/runtime optimization?
14. AWS/Azure services testers touch?
15. Observability/logs in cloud?

## Answers
**1. Docker:** package app+deps; image = template, container = running instance.

**2. Dockerfile:** FROM, COPY, RUN install, CMD run tests; build once, run anywhere.

**3. compose:** spin app+db+selenium together for integration; one `docker compose up`.

**4. Browsers in Docker:** official Playwright/Selenium images; headless, reproducible CI.

**5. volumes/networks:** volumes persist reports; networks connect services.

**6. k8s:** orchestrates containers; testers run jobs/pods for parallel suites; deploy test env.

**7. Why:** consistent env, no "works on my machine", scalable parallel.

**8. Grids:** BrowserStack/SauceLabs/LambdaTest = matrix coverage, real devices.

**9. Data/env:** per-env config, seeded test data, isolated namespaces.

**10. Secrets:** vault/CI secret store, never in code; env vars.

**11. Scale:** xdist/sharding, k8s jobs, grid nodes.

**12. Ephemeral:** spin per-PR env, tear down — clean isolation.

**13. Cost:** headless, spot, parallel sharding, cache images.

**14. AWS/Azure:** S3 artifacts, Lambda, ECS/AKS, Device Farm, Key Vault.

**15. Observability:** centralized logs, traces, metrics; surface flaky/slow tests.
