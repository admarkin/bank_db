CREATE TABLE IF NOT EXISTS bank.account_history (
    history_id BIGINT PRIMARY KEY,
    account_id BIGINT NOT NULL,
    balance DECIMAL(15, 2) NOT NULL,
    currency CHAR(3) NOT NULL,
    status VARCHAR(50) NOT NULL,
    valid_from TIMESTAMP NOT NULL,
    valid_to TIMESTAMP,
    is_current BOOLEAN NOT NULL,

    CONSTRAINT fk_account_history_account
        FOREIGN KEY (account_id)
        REFERENCES bank.account (account_id)
        ON DELETE CASCADE
);
