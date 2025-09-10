-- 8. Найти пары транзакций на одном счёте, где сумма одной транзакции более чем в десять раз больше суммы другой (самосоединение).
SELECT
    t1.transaction_id AS t1_id,
    t2.transaction_id AS t2_id,
    t1.account_id,
    t1.amount AS amount_t1,
    t2.amount AS amount_t2
FROM bank.transaction t1
INNER JOIN bank.transaction t2
    ON t1.account_id = t2.account_id
WHERE t1.amount > 10 * t2.amount;