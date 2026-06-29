# SQL Practice — Queries + Answers (SDET)

Schema: employees(id, name, salary, dept_id, manager_id), departments(id, name)

## Questions
1. 2nd highest salary.
2. Nth highest salary.
3. Employees per department (count).
4. Depts with > 5 employees.
5. Employees earning above dept average.
6. Find duplicates by name.
7. Top earner per department.
8. Employees with no manager.
9. Total salary per dept, sorted desc.
10. Join employees with dept names.

## Answers
```sql
-- 1
SELECT MAX(salary) FROM employees WHERE salary < (SELECT MAX(salary) FROM employees);
-- 2 (Nth)
SELECT DISTINCT salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET N-1;
-- 3
SELECT dept_id, COUNT(*) FROM employees GROUP BY dept_id;
-- 4
SELECT dept_id FROM employees GROUP BY dept_id HAVING COUNT(*) > 5;
-- 5
SELECT e.* FROM employees e WHERE salary > (SELECT AVG(salary) FROM employees WHERE dept_id=e.dept_id);
-- 6
SELECT name FROM employees GROUP BY name HAVING COUNT(*) > 1;
-- 7
SELECT dept_id, name, salary FROM (
  SELECT *, RANK() OVER(PARTITION BY dept_id ORDER BY salary DESC) r FROM employees) t WHERE r=1;
-- 8
SELECT * FROM employees WHERE manager_id IS NULL;
-- 9
SELECT dept_id, SUM(salary) s FROM employees GROUP BY dept_id ORDER BY s DESC;
-- 10
SELECT e.name, d.name FROM employees e JOIN departments d ON e.dept_id=d.id;
```
Drill: write each without looking; know joins, GROUP BY/HAVING, window functions.
