INSERT INTO bank.loan (client_id, loan_type, issue_date, due_date, amount, interest_rate, status, currency, collateral_description)
VALUES
(1, 'mortgage', '2021-03-01', '2031-03-01', 3000000.00, 5.2, 'active', 'RUB', 'Apartment in Moscow'),
(2, 'car', '2022-01-15', '2027-01-15', 1200000.00, 7.0, 'active', 'RUB', 'KIA Sportage'),
(3, 'personal', '2023-06-10', '2026-06-10', 500000.00, 9.5, 'active', 'RUB', 'None'),
(4, 'business', '2020-11-20', '2025-11-20', 800000.00, 6.8, 'closed', 'RUB', 'Equipment lease'),
(5, 'mortgage', '2019-08-01', '2029-08-01', 2500000.00, 5.0, 'active', 'RUB', 'House in Kazan'),
(6, 'car', '2021-09-10', '2026-09-10', 950000.00, 6.7, 'defaulted', 'RUB', 'Hyundai Solaris'),
(7, 'personal', '2023-01-05', '2025-01-05', 300000.00, 10.0, 'active', 'RUB', 'None'),
(8, 'business', '2022-04-01', '2027-04-01', 1500000.00, 7.5, 'active', 'RUB', 'Retail inventory'),
(9, 'mortgage', '2020-06-15', '2030-06-15', 2800000.00, 4.9, 'closed', 'RUB', 'Flat in Saint-Petersburg'),
(10, 'personal', '2022-10-20', '2024-10-20', 200000.00, 11.0, 'active', 'RUB', 'None'),
(11, 'car', '2023-02-01', '2028-02-01', 1100000.00, 7.1, 'active', 'RUB', 'Toyota Camry'),
(12, 'business', '2021-12-12', '2026-12-12', 1000000.00, 6.0, 'active', 'RUB', 'Office equipment'),
(13, 'personal', '2023-05-05', '2026-05-05', 400000.00, 9.0, 'active', 'RUB', 'None'),
(14, 'car', '2022-07-07', '2027-07-07', 980000.00, 6.9, 'closed', 'RUB', 'Mazda 3'),
(15, 'mortgage', '2018-03-01', '2028-03-01', 3200000.00, 4.7, 'defaulted', 'RUB', 'Cottage in Sochi');
