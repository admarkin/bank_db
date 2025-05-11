-- Быстрый поиск текущей версии для конкретного счёта в истории
CREATE INDEX IF NOT EXISTS idx_account_history_curr_acc
    ON bank.account_history(account_id)
    WHERE is_current = TRUE;

-- Поиск всех изменений баланса в хронологическом порядке
CREATE INDEX IF NOT EXISTS idx_account_history_acc_date
    ON bank.account_history(account_id, valid_from);