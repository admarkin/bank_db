-- Просроченные активные кредиты: все займы, по которым дата погашения прошла, а статус — active
CREATE OR REPLACE VIEW bank.v_overdue_loans AS
SELECT
    l.loan_id,
    l.client_id,
    c.first_name,
    c.surname,
    l.issue_date,
    l.due_date,
    l.amount,
    l.interest_rate
FROM bank.loan l
JOIN bank.client c
    ON l.client_id = c.client_id
WHERE
    l.status = 'active'
    AND l.due_date < CURRENT_DATE;

select * from bank.v_overdue_loans