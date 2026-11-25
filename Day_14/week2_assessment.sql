-- Day 14 - Week 2 SQL Assessment

-- Q1. Total income vs total expenses and net balance
SELECT
    SUM(CASE WHEN type = 'Income' THEN amount ELSE 0 END) AS total_income,
    SUM(CASE WHEN type = 'Expense' THEN amount ELSE 0 END) AS total_expense,
    SUM(CASE WHEN type = 'Income' THEN amount ELSE -amount END) AS net_balance
FROM transactions;

-- Q2. Category-wise expense breakdown (highest spending category on top)
SELECT
    category,
    COUNT(*) AS txn_count,
    SUM(amount) AS total_spent,
    ROUND(AVG(amount), 2) AS avg_spent
FROM transactions
WHERE type = 'Expense'
GROUP BY category
ORDER BY total_spent DESC;

-- Q3. Categories where total spending crossed ₹1000
SELECT
    category,
    SUM(amount) AS total_spent
FROM transactions
WHERE type = 'Expense'
GROUP BY category
HAVING SUM(amount) > 1000;

-- Q4. Top 3 Food or Shopping transactions
SELECT merchant, category, amount, txn_date
FROM transactions
WHERE type = 'Expense'
  AND category IN ('Food', 'Shopping')
ORDER BY amount DESC
LIMIT 3;

-- Q5. Update a typo/category and verify, then check UPI spend total
SELECT
    payment_mode,
    COUNT(*) AS count_txns,
    SUM(amount) AS total_amt
FROM transactions
WHERE type = 'Expense'
GROUP BY payment_mode
ORDER BY total_amt DESC;
