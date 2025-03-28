CREATE TABLE IF NOT EXISTS bank.deposit (
    deposit_id BIGSERIAL PRIMARY KEY,
    client_id BIGINT NOT NULL,
    deposit_type VARCHAR(50) NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    amount DECIMAL(15,2) NOT NULL,
    interest_rate DECIMAL(5,2) NOT NULL,
    status deposit_status NOT NULL,
    currency currency_enum NOT NULL,

    CONSTRAINT fk_deposit_client
        FOREIGN KEY (client_id)
        REFERENCES bank.client (client_id)
        ON DELETE CASCADE
);
