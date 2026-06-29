# JMeter — Senior SDET Interview Q&A

## Questions
1. What is performance testing? Types?
2. JMeter architecture & components?
3. Thread Group, ramp-up, loops?
4. Samplers vs Listeners vs Controllers?
5. Assertions in JMeter?
6. Correlation & parameterization?
7. CSV Data Set config?
8. Timers — why?
9. Distributed/load testing?
10. Key metrics: throughput, latency, percentiles?
11. Non-GUI mode & CI?
12. How to find bottlenecks?
13. Baseline vs benchmark vs stress vs soak?
14. Common mistakes that skew results?
15. JMeter vs k6/Gatling?

## Answers
**1. Perf types:** Load, stress, spike, soak/endurance, scalability — validate speed/stability under load.

**2. Architecture:** Test plan -> thread groups (virtual users) -> samplers -> listeners. Run distributed: controller + workers.

**3. Thread Group:** users count, ramp-up (time to start all), loop count. Models concurrency.

**4. Components:** Samplers send requests (HTTP); Controllers manage flow (loop, if); Listeners collect results.

**5. Assertions:** response code, body contains, duration, JSON — validate correctness under load.

**6. Correlation:** extract dynamic values (token, csrf) via regex/JSON extractor, reuse — mandatory for sessions.

**7. CSV config:** feed data-driven users from CSV (login lists).

**8. Timers:** add think-time to mimic real users; constant/Gaussian.

**9. Distributed:** controller drives multiple workers to generate high load.

**10. Metrics:** throughput (req/s), latency, avg/90th/95th/99th percentile, error %. Percentiles matter more than avg.

**11. Non-GUI:** `jmeter -n -t plan.jmx -l result.jtl` in CI; GUI only for editing.

**12. Bottlenecks:** correlate response time spikes with CPU/DB/memory; tune slowest tier.

**13. Variants:** baseline normal, benchmark compare, stress beyond limit, soak long-duration leak hunt.

**14. Mistakes:** GUI mode load, no ramp-up, listeners enabled, single machine saturation.

**15. vs k6/Gatling:** JMeter GUI/plugins; k6 scriptable JS, gatling scala — pick by team skill/CI fit.
