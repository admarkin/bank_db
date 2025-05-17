-- 6. Вывести транзакции для счетов, принадлежащих бизнес-клиентам.
SELECT *
FROM bank.transaction
WHERE account_id IN (
    SELECT account_id
    FROM bank.account
    WHERE client_id IN (
         SELECT client_id
         FROM bank.client
         WHERE client_type = 'business'
    )
);