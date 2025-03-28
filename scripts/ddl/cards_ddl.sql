CREATE TYPE card_status AS ENUM ('active', 'blocked', 'expired');
CREATE TYPE card_type AS ENUM ('debit', 'credit');

CREATE TABLE IF NOT EXISTS bank.card (
    card_id BIGINT PRIMARY KEY,
    account_id BIGINT NOT NULL,
    card_number VARCHAR(20) NOT NULL,
    expiry_date DATE NOT NULL,
    card_type card_type NOT NULL,
    cvv CHAR(3) NOT NULL,
    status card_status NOT NULL,
    issue_date DATE NOT NULL,
    holder_name VARCHAR(100) NOT NULL,

    CONSTRAINT fk_card_account
        FOREIGN KEY (account_id)
        REFERENCES bank.account (account_id)
        ON DELETE CASCADE
);
