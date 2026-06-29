# Database — Senior SDET Interview Q&A

## Questions
1. SQL joins types?
2. WHERE vs HAVING?
3. GROUP BY & aggregates?
4. Primary vs foreign key?
5. Index — why/cost?
6. 2nd highest salary?
7. Find duplicates?
8. Subquery vs join?
9. DELETE vs TRUNCATE vs DROP?
10. ACID & transactions?
11. SQL vs NoSQL?
12. DB validation in tests?
13. Normalization?
14. Connecting Python to DB?
15. Test data setup/teardown?

## Answers
**1. Joins:** inner (match), left/right (keep one side), full, cross.

**2. WHERE vs HAVING:** WHERE before group, HAVING after aggregate.

**3. GROUP BY:** group rows; COUNT/SUM/AVG/MAX/MIN.

**4. PK/FK:** PK unique row id; FK references PK enforce relationship.

**5. Index:** speeds reads, slows writes/storage; index hot columns.

**6. 2nd salary:** `SELECT MAX(sal) FROM emp WHERE sal<(SELECT MAX(sal)...)` or DENSE_RANK.

**7. Duplicates:** GROUP BY col HAVING COUNT(*)>1.

**8. Subquery vs join:** join faster usually; subquery clearer for derived sets.

**9. DELETE/TRUNCATE/DROP:** delete rows (rollback), truncate fast all rows, drop table.

**10. ACID:** atomic/consistent/isolated/durable; transactions commit/rollback.

**11. SQL vs NoSQL:** relational schema vs flexible doc/key-value; pick by data shape.

**12. Validate:** assert DB state after action matches UI/API.

**13. Normalization:** reduce redundancy via tables/keys.

**14. Python DB:** psycopg2/pymysql/sqlalchemy; query, assert.

**15. Test data:** seed before, cleanup after, isolation per test.
