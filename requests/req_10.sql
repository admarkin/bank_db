-- 10. Вывести список клиентов, у которых хотя бы один счёт имеет баланс ниже среднего баланса по всем счетам.
SELECT c.client_id, c.first_name, c.surname
FROM bank.client c
WHERE EXISTS (
    SELECT 1
    FROM bank.account a
    WHERE a.client_id = c.client_id
      AND a.balance < (SELECT AVG(balance) FROM bank.account)
);