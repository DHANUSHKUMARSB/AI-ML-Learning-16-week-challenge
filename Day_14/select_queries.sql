-- Day 14 - SELECT Queries (SQLite)

-- 1. Select all columns
SELECT * FROM transactions;

-- 2. Select only specific columns
SELECT merchant, category, amount
FROM transactions;

-- 3. Column aliases for cleaner output
SELECT
    merchant AS paid_to,
    amount AS amount_inr,
    txn_date AS date
FROM transactions;

-- 4. Get unique categories and payment modes
SELECT DISTINCT category FROM transactions;
SELECT DISTINCT payment_mode FROM transactions;

-- 5. Basic summary using aggregate functions
SELECT
    COUNT(*) AS total_txns,
    SUM(amount) AS total_amount,
    ROUND(AVG(amount), 2) AS avg_amount,
    MIN(amount) AS smallest_txn,
    MAX(amount) AS biggest_txn
FROM transactions
WHERE type = 'Expense';
