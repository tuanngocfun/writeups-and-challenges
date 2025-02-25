-- Begin the test suite
BEGIN;

-- Plan the number of tests (adjust this based on the total number of tests)
SELECT plan(25);

-- 1. DDL Tests (Data Definition Language)
-- Test table creation
SELECT has_table('employees', 'Employees table should exist');
SELECT has_table('customers', 'Customers table should exist');
SELECT has_table('items_ordered', 'Items_ordered table should exist');

-- Test column existence
SELECT has_column('employees', 'id', 'Employees table should have an id column');
SELECT has_column('employees', 'salary', 'Employees table should have a salary column');

-- 2. DML Tests (Data Manipulation Language)
-- Test INSERT
SELECT is(
    (SELECT COUNT(*)::INT FROM employees),
    6,
    'Should have 6 employees after insert'
);

-- Test UPDATE
UPDATE employees SET salary = salary + 1000 WHERE dept = 'HR';
SELECT is(
    (SELECT salary FROM employees WHERE lastname = 'Smith'),
    51000,
    'Alice Smith salary should be updated to 51000'
);

-- Test DELETE
DELETE FROM employees WHERE lastname = 'Black';
SELECT is(
    (SELECT COUNT(*)::INT FROM employees),
    5,
    'Should have 5 employees after deleting Eve Black'
);

-- 3. DQL Tests (Data Query Language)
-- Test SELECT from DML document
SELECT results_eq(
    'SELECT phone FROM employees WHERE userid = 96134',
    $$VALUES ('123-456-7890')$$,
    'Should retrieve Alice Smith''s phone number'
);

-- Test GROUP BY: Counting customers per state
SELECT results_eq(
    $$
    SELECT state, COUNT(*) AS number_of_customers 
    FROM customers 
    GROUP BY state 
    ORDER BY state
    $$,
    $$
    VALUES ('CA', 3::BIGINT), ('FL', 2::BIGINT), ('NY', 3::BIGINT), ('TX', 2::BIGINT)
    $$,
    'Should count customers per state correctly'
);

-- Test GROUP BY with HAVING
SELECT results_eq(
    $$
    SELECT state, COUNT(*) AS number_of_customers 
    FROM customers 
    GROUP BY state 
    HAVING COUNT(*) > 2 
    ORDER BY state
    $$,
    $$VALUES ('CA', 3::BIGINT), ('NY', 3::BIGINT)$$,
    'Should return states with more than 2 customers'
);

-- Test finding highest-paid employee per department (DISTINCT ON method)
SELECT results_eq(
    $$
    SELECT DISTINCT ON (dept) lastname, salary, dept 
    FROM employees 
    ORDER BY dept, salary DESC
    $$,
    $$
    VALUES 
        ('Jones', 61000, 'HR'),
        ('Wilson', 80000, 'IT')
    $$,
    'Should find highest-paid employee per department using DISTINCT ON'
);

-- Test finding highest-paid employee per department (RANK method)
SELECT results_eq(
    $$
    SELECT lastname, salary, dept 
    FROM (
        SELECT lastname, salary, dept, 
               RANK() OVER (PARTITION BY dept ORDER BY salary DESC) AS salary_rank 
        FROM employees
    ) ranked 
    WHERE salary_rank = 1 
    ORDER BY dept
    $$,
    $$
    VALUES 
        ('Jones', 61000, 'HR'),
        ('Wilson', 80000, 'IT')
    $$,
    'Should find highest-paid employee per department using RANK'
);

-- 4. DCL Tests (Data Control Language)
-- Create a test role and grant privileges
DO $$
BEGIN
    EXECUTE 'CREATE ROLE test_user';
EXCEPTION WHEN OTHERS THEN
    RAISE NOTICE 'Role test_user already exists';
END;
$$;

GRANT SELECT ON employees TO test_user;
SELECT ok(
    (SELECT has_privilege('test_user', 'employees', 'SELECT')),
    'test_user should have SELECT privilege on employees'
);

-- Revoke privilege and test
REVOKE SELECT ON employees FROM test_user;
SELECT ok(
    NOT (SELECT has_privilege('test_user', 'employees', 'SELECT')),
    'test_user should no longer have SELECT privilege on employees'
);

-- 5. TCL Tests (Transaction Control Language)
-- Test transaction with rollback
BEGIN;
INSERT INTO employees (firstname, lastname, salary, dept, phone, userid) 
VALUES ('Grace', 'Hopper', 90000, 'IT', '789-012-3456', 96140);
SELECT is(
    (SELECT COUNT(*)::INT FROM employees),
    6,
    'Should have 6 employees inside transaction'
);
ROLLBACK;

SELECT is(
    (SELECT COUNT(*)::INT FROM employees),
    5,
    'Should revert to 5 employees after rollback'
);

-- Test transaction with commit
BEGIN;
INSERT INTO employees (firstname, lastname, salary, dept, phone, userid) 
VALUES ('Grace', 'Hopper', 90000, 'IT', '789-012-3456', 96140);
COMMIT;

SELECT is(
    (SELECT COUNT(*)::INT FROM employees),
    6,
    'Should have 6 employees after commit'
);

-- Additional Tests from Provided Documents
-- Test GROUP BY: Max and min prices per item
SELECT results_eq(
    $$
    SELECT item, MAX(price) AS highest_price, MIN(price) AS lowest_price 
    FROM items_ordered 
    GROUP BY item 
    ORDER BY item
    $$,
    $$
    VALUES 
        ('Keyboard', 65, 50),
        ('Laptop', 1300, 1000),
        ('Monitor', 300, 200),
        ('Mouse', 40, 30),
        ('Phone', 900, 900),
        ('Tablet', 600, 600)
    $$,
    'Should calculate max and min prices per item'
);

-- Test GROUP BY: Orders and total spending per customer
SELECT results_eq(
    $$
    SELECT customerid, COUNT(*) AS order_count, SUM(price) AS total_spent 
    FROM items_ordered 
    GROUP BY customerid 
    ORDER BY customerid
    $$,
    $$
    VALUES 
        (101, 2::BIGINT, 1340),
        (102, 2::BIGINT, 365),
        (103, 2::BIGINT, 1500),
        (104, 2::BIGINT, 1030),
        (105, 2::BIGINT, 250)
    $$,
    'Should calculate order count and total spent per customer'
);

-- Finish the test suite
SELECT * FROM finish();

-- Roll back all changes to keep the database clean
ROLLBACK;
