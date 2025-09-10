-- Перед удалением счёта — запрещаем, если на нём остались деньги
CREATE OR REPLACE FUNCTION bank.fn_trg_account_before_delete()
  RETURNS trigger AS $$
BEGIN
  IF OLD.balance <> 0 THEN
    RAISE EXCEPTION 'Cannot delete account %: balance is not zero (has %).', OLD.account_id, OLD.balance;
  END IF;
  RETURN OLD;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_account_before_delete
  BEFORE DELETE ON bank.account
  FOR EACH ROW
  EXECUTE FUNCTION bank.fn_trg_account_before_delete();