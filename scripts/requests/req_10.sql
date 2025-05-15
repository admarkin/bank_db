-- 10. Вывести список клиентов, у которых хотя бы один счёт имеет баланс ниже среднего баланса по всем счетам.
SELECT c.client_id, c.first_name, c.surname, account.balance
FROM bank.client c join bank.account
on c.client_id = account.client_id
WHERE EXISTS (
    SELECT 1
    FROM bank.account a
    WHERE a.client_id = c.client_id
      AND a.balance < (SELECT AVG(balance) FROM bank.account)
);