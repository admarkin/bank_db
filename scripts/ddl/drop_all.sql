DROP TABLE IF EXISTS
    bank.account_history,
    bank.transaction,
    bank.card,
    bank.loan,
    bank.deposit,
    bank.account,
    bank.client,
    bank.employee
CASCADE;

DROP TYPE IF EXISTS client_type_enum;
DROP TYPE IF EXISTS account_status;
DROP TYPE IF EXISTS account_type;
DROP TYPE IF EXISTS card_status;
DROP TYPE IF EXISTS card_type;
DROP TYPE IF EXISTS transaction_status;
DROP TYPE IF EXISTS transaction_type;
DROP TYPE IF EXISTS deposit_status;
DROP TYPE IF EXISTS loan_status;
DROP TYPE IF EXISTS employee_position;
DROP TYPE IF EXISTS currency_enum;
