CREATE DATABASE employee_project;

USE employee_project;

CREATE TABLE employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    education VARCHAR(50),
    joining_year INT,
    city VARCHAR(50),
    payment_tier INT,
    age INT,
    gender VARCHAR(10),
    ever_benched INT,
    experience INT,
    leave_or_not INT,
    experience_level VARCHAR(20)
);
