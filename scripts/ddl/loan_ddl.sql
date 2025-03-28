CREATE TYPE loan_status AS ENUM ('active', 'closed', 'defaulted');

CREATE TABLE IF NOT EXISTS bank.loan (
    loan_id BIGINT PRIMARY KEY,
    client_id BIGINT NOT NULL,
    loan_type VARCHAR(50) NOT NULL,
    issue_date DATE NOT NULL,
    due_date DATE NOT NULL,
    amount DECIMAL(15,2) NOT NULL,
    interest_rate DECIMAL(5,2) NOT NULL,
    status loan_status NOT NULL,
    currency currency_enum NOT NULL,
    collateral_description TEXT,

    CONSTRAINT fk_loan_client
        FOREIGN KEY (client_id)
        REFERENCES bank.client (client_id)
        ON DELETE CASCADE
);
