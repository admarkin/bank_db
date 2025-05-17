-- Процедура: перевести деньги между двумя счетами
CREATE OR REPLACE PROCEDURE bank.proc_transfer_funds(
    p_src_account_id  BIGINT,
    p_dest_account_id BIGINT,
    p_amount          NUMERIC(15,2)
)
LANGUAGE plpgsql
AS $$
BEGIN
  -- 1) Снимем с исходного
  CALL bank.proc_deposit_funds(p_src_account_id, -p_amount);

  -- 2) Зачислим на целевой
  CALL bank.proc_deposit_funds(p_dest_account_id, p_amount);

  -- 3) Логируем сам факт перевода — две отдельных записи
  INSERT INTO bank.transaction(
    account_id,
    transaction_type,
    amount,
    transaction_date,
    description,
    status
  )
  VALUES (
    p_src_account_id,
    'transfer',
    -p_amount,
    NOW(),
    FORMAT('Перевод на счёт %s', p_dest_account_id),
    'completed'
  );
  INSERT INTO bank.transaction(
    account_id,
    transaction_type,
    amount,
    transaction_date,
    description,
    status
  )
  VALUES (
    p_dest_account_id,
    'transfer',
    p_amount,
    NOW(),
    FORMAT('Перевод со счёта %s', p_src_account_id),
    'completed'
  );
END;
$$;

call bank.proc_transfer_funds(2,1, 10000);
select * from bank.account;