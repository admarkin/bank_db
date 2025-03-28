-- 5. Найти клиентов, у которых баланс на любом счёте выше среднего по всем счетам.
SELECT DISTINCT client_id
FROM bank.account
WHERE balance > (SELECT AVG(balance) FROM bank.account);