-- При изменении баланса — закрываем старую историю и добавляем новую
CREATE OR REPLACE FUNCTION bank.fn_trg_account_after_update()
  RETURNS trigger AS $$
BEGIN
  IF NEW.balance IS DISTINCT FROM OLD.balance THEN
    -- закрываем прежнюю запись
    UPDATE bank.account_history
      SET is_current = FALSE,
          valid_to    = NOW()
      WHERE account_id = OLD.account_id
        AND is_current = TRUE;

    -- создаём новую
    INSERT INTO bank.account_history(
      account_id, balance, currency, status, valid_from, valid_to, is_current
    )
    VALUES (
      NEW.account_id,
      NEW.balance,
      NEW.currency,
      NEW.status,
      NOW(),
      NULL,
      TRUE
    );
  END IF;
  RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_account_after_update
  AFTER UPDATE ON bank.account
  FOR EACH ROW
  WHEN (OLD.balance IS DISTINCT FROM NEW.balance)
  EXECUTE FUNCTION bank.fn_trg_account_after_update();