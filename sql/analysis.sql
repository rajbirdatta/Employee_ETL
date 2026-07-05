-- Show all employees
SELECT * FROM employees;

-- Total employees
SELECT COUNT(*) FROM employees;

-- Number of employees in each department
SELECT department, COUNT(*)
FROM employees
GROUP BY department;

-- Average salary by department
SELECT department, AVG(salary)
FROM employees
GROUP BY department;

-- Employees sorted by salary
SELECT *
FROM employees
ORDER BY salary DESC;

-- Employees earning more than 60000
SELECT *
FROM employees
WHERE salary > 60000;

-- Highest salary
SELECT MAX(salary)
FROM employees;

-- Lowest salary
SELECT MIN(salary)
FROM employees;