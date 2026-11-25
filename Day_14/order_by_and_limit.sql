-- Day 14 - ORDER BY and LIMIT (SQLite)

-- 1. Sort expenses from highest to lowest
SELECT merchant, category, amount
FROM transactions
WHERE type = 'Expense'
ORDER BY amount DESC;

-- 2. Top 3 biggest expenses
SELECT merchant, category, amount, txn_date
FROM transactions
WHERE type = 'Expense'
ORDER BY amount DESC
LIMIT 3;

-- 3. Smallest 3 expenses
SELECT merchant, category, amount
FROM transactions
WHERE type = 'Expense'
ORDER BY amount ASC
LIMIT 3;

-- 4. Multi-column sort: category A-Z, then highest amount first inside each category
SELECT category, merchant, amount
FROM transactions
WHERE type = 'Expense'
ORDER BY category ASC, amount DESC;

-- 5. Pagination using LIMIT and OFFSET (skip first 3 rows, show next 3)
SELECT id, merchant, amount, txn_date
FROM transactions
ORDER BY txn_date DESC, id DESC
LIMIT 3 OFFSET 3;
