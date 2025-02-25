-- Create the database and enable pgTAP
CREATE DATABASE test_db;
\c test_db
CREATE EXTENSION pgtap;

-- DDL: Create tables
CREATE TABLE employees (
    id SERIAL PRIMARY KEY,
    firstname VARCHAR(50),
    lastname VARCHAR(50),
    salary INT,
    dept VARCHAR(10),
    phone VARCHAR(15),
    userid INT UNIQUE
);

CREATE TABLE customers (
    id SERIAL PRIMARY KEY,
    state VARCHAR(2)
);

CREATE TABLE items_ordered (
    id SERIAL PRIMARY KEY,
    customerid INT,
    item VARCHAR(50),
    price INT
);

-- DML: Insert sample data
INSERT INTO employees (firstname, lastname, salary, dept, phone, userid) VALUES
    ('Alice', 'Smith', 50000, 'HR', '123-456-7890', 96134),
    ('Bob', 'Jones', 60000, 'HR', '234-567-8901', 96135),
    ('Charlie', 'Brown', 70000, 'IT', '345-678-9012', 96136),
    ('Dave', 'White', 75000, 'IT', '456-789-0123', 96137),
    ('Eve', 'Black', 55000, 'HR', '567-890-1234', 96138),
    ('Frank', 'Wilson', 80000, 'IT', '678-901-2345', 96139);

INSERT INTO customers (state) VALUES
    ('CA'), ('CA'), ('CA'), ('FL'), ('FL'), ('NY'), ('NY'), ('NY'), ('TX'), ('TX');

INSERT INTO items_ordered (customerid, item, price) VALUES
    (101, 'Laptop', 1300),
    (101, 'Mouse', 40),
    (102, 'Monitor', 300),
    (102, 'Keyboard', 65),
    (103, 'Phone', 900),
    (103, 'Tablet', 600),
    (104, 'Laptop', 1000),
    (104, 'Mouse', 30),
    (105, 'Monitor', 200),
    (105, 'Keyboard', 50);
