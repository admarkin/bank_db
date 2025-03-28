-- 3. Вывести клиентов, у которых более одного счёта.
SELECT
    client_id,
    COUNT(*) AS account_count
FROM bank.account
GROUP BY client_id
HAVING COUNT(*) > 1;