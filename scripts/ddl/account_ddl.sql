CREATE TABLE IF NOT EXISTS bank.account (
    account_id BIGSERIAL PRIMARY KEY,
    client_id BIGINT NOT NULL,
    open_date DATE NOT NULL,
    balance DECIMAL(15,2) NOT NULL,
    account_type account_type NOT NULL,
    currency currency_enum NOT NULL,
    status account_status NOT NULL,

    CONSTRAINT fk_account_client
        FOREIGN KEY (client_id)
        REFERENCES bank.client (client_id)
        ON DELETE CASCADE
);