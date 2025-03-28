-- 4. Вывести все транзакции для конкретного счёта (account_id = 1) с сортировкой по дате (от новых к старым).
SELECT *
FROM bank.transaction
WHERE account_id = 1
ORDER BY transaction_date DESC;