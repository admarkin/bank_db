CREATE TABLE IF NOT EXISTS bank.employee (
    employee_id BIGINT PRIMARY KEY,
    first_name VARCHAR(100) NOT NULL,
    surname VARCHAR(100) NOT NULL,
    passport_number VARCHAR(20),
    position VARCHAR(100) NOT NULL,
    branch VARCHAR(100) NOT NULL,
    phone_number VARCHAR(20),
    email VARCHAR(100)
);