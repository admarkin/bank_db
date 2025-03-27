CREATE TABLE IF NOT EXISTS bank.account (
    account_id BIGINT PRIMARY KEY,
    client_id BIGINT NOT NULL,
    open_date DATE NOT NULL,
    balance DECIMAL(15, 2) NOT NULL,
    account_type VARCHAR(50) NOT NULL,
    currency CHAR(3) NOT NULL,
    status VARCHAR(50) NOT NULL,

    CONSTRAINT fk_account_client
        FOREIGN KEY (client_id)
        REFERENCES bank.client (client_id)
        ON DELETE CASCADE
);
