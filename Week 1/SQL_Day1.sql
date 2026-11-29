/* These are create statements for the tables departments and employees, along with some sample data insertion and a query to retrieve employee information.

CREATE TABLE departments (
    department_id INT PRIMARY KEY,
    department_name VARCHAR(50)
);

CREATE TABLE employees (
    employee_id INT PRIMARY KEY,
    employee_name VARCHAR(50),
    department_id INT,
    salary NUMERIC(10,2),
    manager_id INT,
    hire_date DATE,
    FOREIGN KEY (department_id)
        REFERENCES departments(department_id)
);

INSERT INTO departments VALUES
(10, 'Data Engineering'),
(20, 'Analytics'),
(30, 'Testing'),
(40, 'HR');

INSERT INTO employees VALUES
(1, 'Rahul', 10, 85000, NULL, '2022-01-10'),
(2, 'Priya', 10, 75000, 1, '2023-03-15'),
(3, 'Amit', 20, 65000, 1, '2023-06-20'),
(4, 'Sneha', 20, 70000, 3, '2024-02-01'),
(5, 'Karan', 30, 55000, 1, '2024-05-12'),
(6, 'Neha', 10, 90000, 1, '2021-11-05'),
(7, 'Vikas', 30, 60000, 5, '2022-08-18'),
(8, 'Anjali', 40, 50000, NULL, '2025-01-10');


select * from employees;

*/


select department_id,
count(*) as total_employees,
round(avg(salary), 2) as avg_salary
from employees
group by department_id
order by department_id;




