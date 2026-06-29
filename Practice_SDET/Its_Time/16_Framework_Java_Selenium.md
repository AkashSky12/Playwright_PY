# Automation Framework — Java + Selenium (Senior SDET)

## Questions
1. Walk through your framework design.
2. Folder structure?
3. Build tool & TestNG/JUnit?
4. POM & PageFactory?
5. Driver management & parallel?
6. Config & multi-env?
7. Data-driven (Excel/JSON)?
8. Reporting (Extent/Allure)?
9. Logging & screenshots on fail?
10. Retry/flaky handling?
11. CI integration?
12. How to scale to 1000 tests?
13. Common challenges?
14. How keep maintainable?
15. Migrate to Playwright — why?

## Answers
**1. Design:** layered — tests / pages / utils / config / data / reports. TestNG runner, Maven, ThreadLocal WebDriver, POM, Extent report, Jenkins.

**2. Structure:** `src/test/java/{tests,pages,base,utils}`, `resources/{config,data,drivers}`, testng.xml, pom.xml.

**3. Build/runner:** Maven + TestNG (groups, parallel, dependsOn). JUnit5 alt.

**4. POM/PageFactory:** each page = locators + actions; BasePage common; PageFactory @FindBy optional.

**5. Driver:** factory + ThreadLocal<WebDriver>; init in @BeforeMethod, quit @AfterMethod; parallel via testng.

**6. Config:** properties per env, system prop override `-Denv=qa`.

**7. Data:** Apache POI/JSON + @DataProvider.

**8. Reporting:** Extent/Allure, screenshots, steps, history.

**9. Logging:** Log4j2; screenshot in ITestListener onFailure.

**10. Retry:** IRetryAnalyzer; quarantine; root-cause flaky.

**11. CI:** Maven goal in Jenkins, parallel/grid, archive reports.

**12. Scale:** parallel + grid/cloud, smoke vs full, sharding, stable locators.

**13. Challenges:** flakiness, sync, data, env; solved via waits/isolation.

**14. Maintain:** POM, DRY utils, naming, reviews, no hardcoding.

**15. Migrate:** PW auto-wait, faster, less flaky, trace — modernization.
