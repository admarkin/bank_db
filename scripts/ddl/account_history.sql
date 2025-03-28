CREATE TABLE IF NOT EXISTS bank.account_history (
    history_id BIGSERIAL PRIMARY KEY,
    account_id BIGINT NOT NULL,
    balance DECIMAL(15,2) NOT NULL,
    currency currency_enum NOT NULL,
    status account_status NOT NULL,
    valid_from TIMESTAMP NOT NULL,
    valid_to TIMESTAMP,
    is_current BOOLEAN NOT NULL,

    CONSTRAINT fk_account_history
        FOREIGN KEY (account_id)
        REFERENCES bank.account (account_id)
        ON DELETE CASCADE
);
