-- Ускоренный запрос по дате транзакций (для отчётов за какой-то период)
CREATE INDEX IF NOT EXISTS idx_transaction_date
    ON bank.transaction(transaction_date);
