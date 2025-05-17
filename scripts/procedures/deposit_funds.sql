-- Процедура: положить деньги на счёт
-- Обновляет баланс, пишет транзакцию и обновляет историю
CREATE OR REPLACE PROCEDURE bank.proc_deposit_funds(
    p_account_id BIGINT,
    p_amount     NUMERIC(15,2)
)
LANGUAGE plpgsql
AS $$
BEGIN
  -- Обновляем баланс
  UPDATE bank.account
    SET balance = balance + p_amount
    WHERE account_id = p_account_id;

  -- Фиксируем операцию в журнале транзакций
  INSERT INTO bank.transaction(
    account_id,
    transaction_type,
    amount,
    transaction_date,
    description,
    status
  )
  VALUES (
    p_account_id,
    'deposit',
    p_amount,
    NOW(),
    'Процедура deposit_funds',
    'completed'
  );
-- Обновляем историю (снимаем флаг у старой и добавляем новую запись)
  UPDATE bank.account_history
    SET is_current = FALSE,
        valid_to    = NOW()
    WHERE account_id = p_account_id
      AND is_current = TRUE;

  INSERT INTO bank.account_history(
    account_id, balance, currency, status, valid_from, valid_to, is_current
  )
  SELECT account_id, balance, currency, status, NOW(), NULL, TRUE
  FROM bank.account
  WHERE account_id = p_account_id;
END;
$$;

CALL bank.proc_deposit_funds(1, 993.00);