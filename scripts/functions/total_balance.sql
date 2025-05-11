-- Функция: получить суммарный баланс по всем счетам клиента
CREATE OR REPLACE FUNCTION bank.fn_get_client_total_balance(
    p_client_id BIGINT
) RETURNS NUMERIC(18,2)
LANGUAGE sql
AS $$
  SELECT COALESCE(SUM(balance),0)
  FROM bank.account
  WHERE client_id = p_client_id;
$$;

SELECT bank.fn_get_client_total_balance(1) AS total_balance;