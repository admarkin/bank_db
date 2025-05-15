-- 2. Подсчитать количество счетов у каждого клиента.
SELECT
    client_id,
    COUNT(*) AS account_count
FROM bank.account
GROUP BY client_id;