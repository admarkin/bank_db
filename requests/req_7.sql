-- 7. Вывести 5 клиентов (по client_id), пропустив первого, с использованием LIMIT и OFFSET.
SELECT *
FROM bank.client
ORDER BY client_id
LIMIT 5 OFFSET 1;