CREATE TYPE employee_position AS ENUM ('manager', 'operator', 'consultant', 'boss', 'big boss', 'mr.President');

CREATE TABLE IF NOT EXISTS bank.employee (
    employee_id BIGINT PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    surname VARCHAR(100) NOT NULL,
    passport_number VARCHAR(20),
    position employee_position NOT NULL,
    branch VARCHAR(100) NOT NULL,
    phone_number VARCHAR(20),
    email VARCHAR(100)
);