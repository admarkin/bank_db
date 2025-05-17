-- 1. Вывести список клиентов с информацией о сотруднике, который их обслуживает.
SELECT
    c.client_id,
    c.first_name,
    c.surname,
    e.first_name AS emp_first_name,
    e.surname AS emp_surname
FROM bank.client c
LEFT JOIN bank.employee e
    ON c.employee_id = e.employee_id;