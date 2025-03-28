CREATE SCHEMA IF NOT EXISTS bank;

CREATE TYPE card_status AS ENUM ('active', 'blocked', 'expired');
CREATE TYPE card_type AS ENUM ('debit', 'credit');
CREATE TYPE client_type_enum AS ENUM ('individual', 'business');
CREATE TYPE deposit_status AS ENUM ('active', 'closed');
CREATE TYPE currency_enum AS ENUM ('USD', 'EUR', 'RUB');
CREATE TYPE employee_position AS ENUM ('manager', 'operator', 'consultant', 'boss', 'big boss', 'mr.President');
CREATE TYPE loan_status AS ENUM ('active', 'closed', 'defaulted');
CREATE TYPE transaction_status AS ENUM ('pending', 'completed', 'failed');
CREATE TYPE account_status AS ENUM ('active', 'closed', 'frozen');
CREATE TYPE account_type AS ENUM ('checking', 'savings', 'investment');
CREATE TYPE transaction_type AS ENUM ('deposit', 'withdrawal', 'transfer',
    'payment', 'purchase', 'salary', 'pension', 'tax_payment',
    'loan_payment', 'loan_disbursement', 'fee', 'refund', 'cashback',
    'interest_income', 'investment_income', 'service_payment');