-- Сводка по клиентам: количество счетов и суммарный баланс по каждому клиенту
CREATE OR REPLACE VIEW bank.v_client_balance AS
SELECT
    c.client_id,
    c.first_name,
    c.surname,
    COUNT(a.account_id)      AS account_count,
    COALESCE(SUM(a.balance),0) AS total_balance
FROM bank.client c
LEFT JOIN bank.account a
    ON c.client_id = a.client_id
GROUP BY
    c.client_id,
    c.first_name,
    c.surname;

select * from bank.v_client_balance