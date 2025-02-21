# Finding the Highest-Paid Employee per Department in SQL

## Employee Data Table

Below is a sample dataset for the `employee` table:

```markdown
| id | firstname | lastname | salary | dept |
|----|-----------|----------|--------|------|
| 1  | Alice     | Smith    | 50000  | HR   |
| 2  | Bob       | Jones    | 60000  | HR   |
| 3  | Charlie   | Brown    | 70000  | IT   |
| 4  | Dave      | White    | 75000  | IT   |
| 5  | Eve       | Black    | 55000  | HR   |
| 6  | Frank     | Wilson   | 80000  | IT   |
```

### Explanation:
- `id`: Unique identifier for each employee.
- `firstname`: Employee's first name.
- `lastname`: Employee's last name.
- `salary`: Employee's salary.
- `dept`: Department to which the employee belongs.

This dataset will be used in various SQL queries to retrieve the highest salary per department.

## Overview
A common SQL challenge is retrieving the **highest-paid employee(s) per department**, including their **lastname, salary, and department**.

### Incorrect Approach
```sql
SELECT lastname, MAX(salary), dept
FROM employee
GROUP BY dept, lastname;
```
🚨 **Issue**: This query groups by both `dept` and `lastname`, listing **all employees separately** instead of finding the highest-paid per department.

## Correct Approaches
Each method ensures that **only the highest-paid employee(s) per department** is retrieved.

### **1. Using a Subquery in `WHERE` Clause** ([GeeksforGeeks](https://www.geeksforgeeks.org/sql-query-to-find-the-highest-salary-of-each-department/))
✅ **Works in all SQL databases**  
```sql
SELECT lastname, salary, dept
FROM employee
WHERE (dept, salary) IN (
    SELECT dept, MAX(salary) 
    FROM employee 
    GROUP BY dept
);
```
🔹 **Pros**: Simple and easy to understand  
🔹 **Cons**: May be **slower** on large datasets  

### **2. Using `JOIN` with a Subquery** ([Stack Overflow](https://stackoverflow.com/questions/24212414/highest-salary-in-each-department))
✅ **Optimized for performance**  
```sql
SELECT e.lastname, e.salary, e.dept
FROM employee e
JOIN (
    SELECT dept, MAX(salary) AS max_salary 
    FROM employee 
    GROUP BY dept
) max_salary_per_dept
ON e.dept = max_salary_per_dept.dept 
AND e.salary = max_salary_per_dept.max_salary;
```
🔹 **Pros**: Faster than subqueries; works in all databases  
🔹 **Cons**: Slightly more complex syntax  

### **3. Using `RANK()` Window Function** ([LearnSQL.com](https://learnsql.com/blog/find-top-salaries-by-department-with-sql/))
✅ **Best for large datasets, supports ties**  
```sql
SELECT lastname, salary, dept
FROM (
    SELECT lastname, salary, dept,
           RANK() OVER (PARTITION BY dept ORDER BY salary DESC) AS salary_rank
    FROM employee
) ranked
WHERE salary_rank = 1;
```
🔹 **Pros**: Efficient and handles **ties (same salary)** well  
🔹 **Cons**: Requires **modern SQL databases**  

### **4. PostgreSQL-Specific: `DISTINCT ON`** ([GeeksforGeeks](https://www.geeksforgeeks.org/postgresql-distinct-on/))
✅ **Most concise method in PostgreSQL**
```sql
SELECT DISTINCT ON (dept) lastname, salary, dept
FROM employee
ORDER BY dept, salary DESC;
```
🔹 **Pros**: Super fast and concise  
🔹 **Cons**: PostgreSQL-specific  

### **5. SQL Server-Specific: `CROSS APPLY`** ([MSSQLTips](https://www.mssqltips.com/sqlservertip/4654/sql-server-cross-apply-and-outer-apply-helpful-examples/))
✅ **Only in SQL Server**
```sql
SELECT ed.lastname, ed.salary, ed.dept
FROM employee ed
CROSS APPLY (SELECT MAX(salary) AS max_salary FROM employee WHERE dept = ed.dept) max_sal
WHERE ed.salary = max_sal.max_salary;
```
🔹 **Pros**: Useful for **correlated subqueries**  
🔹 **Cons**: **Less efficient** than `JOIN` for this case  

### **6. Handling Multiple Top Earners with `STRING_AGG()`** ([SQL Server Tutorial](https://www.sqlservertutorial.net/sql-server-string-functions/sql-server-string_agg-function/))
✅ **Returns all employees in one row per department**  
```sql
SELECT dept, STRING_AGG(lastname, ', ') AS top_earners, MAX(salary) AS max_salary
FROM employee
WHERE (dept, salary) IN (
    SELECT dept, MAX(salary) FROM employee GROUP BY dept
)
GROUP BY dept;
```
🔹 **Pros**: Aggregates multiple employees into **one row per department**  
🔹 **Cons**: Only available in **SQL Server (2017+) & PostgreSQL**  

## Comparison Table
| **Method** | **Best for** | **Performance** | **Available in** |
|------------|-------------|-----------------|------------------|
| **Subquery in `WHERE`** | Simple queries | ✅ Medium | All SQL |
| **JOIN with MAX()** | Performance | ✅✅ Fast | All SQL |
| **RANK() Window Function** | Large datasets | ✅✅✅ Very Fast | All SQL (w/ Window Functions) |
| **DISTINCT ON** | PostgreSQL users | ✅✅✅ Very Fast | PostgreSQL |
| **CROSS APPLY** | SQL Server users | ✅✅ Fast | SQL Server |
| **STRING_AGG()** | Listing multiple top earners | ✅✅ Medium | SQL Server, PostgreSQL |

## **Final Recommendations**
- **Best Standard SQL Method**: `JOIN` with `MAX(salary)`.
- **Best for Large Datasets**: `RANK()` window function.
- **Best for PostgreSQL**: `DISTINCT ON`.
- **Best for SQL Server**: `CROSS APPLY`.
- **Best for Aggregating Multiple Employees**: `STRING_AGG()`.

---
### **References & Further Reading**
1. [SQL Query to Find the Highest Salary of Each Department - GeeksforGeeks](https://www.geeksforgeeks.org/sql-query-to-find-the-highest-salary-of-each-department/)
2. [Highest Salary in Each Department - Stack Overflow](https://stackoverflow.com/questions/24212414/highest-salary-in-each-department)
3. [Find Top Salaries by Department with SQL - LearnSQL.com](https://learnsql.com/blog/find-top-salaries-by-department-with-sql/)
4. [PostgreSQL DISTINCT ON - GeeksforGeeks](https://www.geeksforgeeks.org/postgresql-distinct-on/)
5. [SQL Server CROSS APPLY and OUTER APPLY Examples - MSSQLTips](https://www.mssqltips.com/sqlservertip/4654/sql-server-cross-apply-and-outer-apply-helpful-examples/)
6. [SQL Server STRING_AGG Function - SQL Server Tutorial](https://www.sqlservertutorial.net/sql-server-string-functions/sql-server-string_agg-function/)

