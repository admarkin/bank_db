CREATE TYPE client_type_enum AS ENUM ('individual', 'business');

CREATE TABLE IF NOT EXISTS bank.client (
    client_id BIGINT PRIMARY KEY,
    client_type client_type_enum NOT NULL,
    first_name VARCHAR(100) NOT NULL,
    surname VARCHAR(100) NOT NULL,
    passport_number VARCHAR(20),
    email VARCHAR(100),
    phone VARCHAR(20),
    registration_date DATE NOT NULL,
    employee_id BIGINT,

    CONSTRAINT fk_client_employee
        FOREIGN KEY (employee_id)
        REFERENCES bank.employee (employee_id)
        ON DELETE SET NULL
);