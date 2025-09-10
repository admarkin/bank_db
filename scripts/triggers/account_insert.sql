-- После создания счёта — сразу заводим первую запись в history
CREATE OR REPLACE FUNCTION bank.fn_trg_account_after_insert()
  RETURNS trigger AS $$
BEGIN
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
  RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_account_after_insert
  AFTER INSERT ON bank.account
  FOR EACH ROW
  EXECUTE FUNCTION bank.fn_trg_account_after_insert();