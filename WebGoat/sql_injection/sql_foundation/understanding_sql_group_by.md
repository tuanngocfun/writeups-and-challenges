# Data Manipulation Language (DML)

As implied by the name, Data Manipulation Language (DML) deals with the manipulation of data. Many of the most common SQL statements, including `SELECT`, `INSERT`, `UPDATE`, and `DELETE`, may be categorized as DML statements. DML statements may be used for:

- **Requesting records** (`SELECT`)
- **Adding records** (`INSERT`)
- **Deleting records** (`DELETE`)
- **Modifying existing records** (`UPDATE`)

If an attacker succeeds in "injecting" DML statements into an SQL database, they can violate:

- **Confidentiality** (using `SELECT` statements)
- **Integrity** (using `UPDATE` statements)
- **Availability** (using `DELETE` or `UPDATE` statements)

### DML Commands
- `SELECT` - Retrieve data from a database
- `INSERT` - Insert data into a database
- `UPDATE` - Updates existing data within a database
- `DELETE` - Delete records from a database

#### Example Query: Retrieve Data
```sql
SELECT phone
FROM employees
WHERE userid = 96134;
```
This statement retrieves the phone number of the employee who has the `userid` 96134.

---

## GROUP BY Clause in SQL

The `GROUP BY` clause in SQL groups rows with the same values for analysis, often with functions like `COUNT`, `SUM`, `MAX`, and `MIN`.

### Understanding the `GROUP BY` Clause
The `GROUP BY` clause organizes data into groups based on shared values in specified columns, enabling the use of aggregate functions.

### Common Aggregate Functions Used with `GROUP BY`
- `COUNT(expression)`: Counts the number of records in each group.
- `SUM(expression)`: Calculates the total sum of a numeric column for each group.
- `AVG(expression)`: Computes the average value of a numeric column in each group.
- `MIN(expression)`: Finds the minimum value in each group.
- `MAX(expression)`: Determines the maximum value in each group.

### Example Queries

#### 1. Counting Customers Per State
```sql
SELECT state, COUNT(*) AS number_of_customers
FROM customers
GROUP BY state;
```
**Table Output:**

| state | number_of_customers |
|-------|---------------------|
| CA    | 3                   |
| FL    | 2                   |
| NY    | 3                   |
| TX    | 2                   |

#### 2. Finding Maximum and Minimum Prices Per Item
```sql
SELECT item, MAX(price) AS highest_price, MIN(price) AS lowest_price
FROM items_ordered
GROUP BY item;
```
**Table Output:**

| item     | highest_price | lowest_price |
|----------|--------------|--------------|
| Keyboard |  65          |  50          |
| Laptop   | 1300         | 1000         |
| Monitor  | 300          | 200          |
| Mouse    | 40           | 30           |
| Phone    | 900          | 700          |
| Tablet   | 600          | 500          |

#### 3. Counting Orders and Total Spending Per Customer
```sql
SELECT customerid, COUNT(*) AS order_count, SUM(price) AS total_spent
FROM items_ordered
GROUP BY customerid;
```
**Table Output:**

| customerid | order_count | total_spent |
|------------|------------|-------------|
| 101        | 2          | 1900        |
| 102        | 2          | 1100        |
| 103        | 2          | 660         |
| 104        | 2          | 1240        |
| 105        | 2          | 1300        |

### Important Considerations

- **Data Structure Awareness**: Ensure you understand the table structure. If each row in `items_ordered` represents a single item per order, counting rows gives the number of items ordered, not the number of distinct orders.
- **Using `HAVING` with `GROUP BY`**: `HAVING` filters groups after aggregation.

#### Example:
```sql
SELECT state, COUNT(*) AS number_of_customers
FROM customers
GROUP BY state
HAVING COUNT(*) > 10;
```

This query filters states with more than 10 customers.

### Conclusion

The `GROUP BY` clause is a powerful SQL feature for summarizing data. Proper use ensures meaningful insights and avoids common pitfalls. By understanding how to apply `GROUP BY` with aggregate functions, users can perform comprehensive data analysis effectively.


