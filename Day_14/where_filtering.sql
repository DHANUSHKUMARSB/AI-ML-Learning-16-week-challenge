-- Day 14 - WHERE Filtering (SQLite)

-- 1. Expenses above ₹400
SELECT merchant, category, amount
FROM transactions
WHERE type = 'Expense' AND amount > 400;

-- 2. Combining AND / OR (watch parentheses!)
SELECT merchant, category, amount, payment_mode
FROM transactions
WHERE type = 'Expense'
  AND (category = 'Food' OR category = 'Travel');

-- 3. Using IN instead of multiple ORs
SELECT merchant, category, amount
FROM transactions
WHERE category IN ('Food', 'Shopping');

-- 4. Range check with BETWEEN (inclusive)
SELECT merchant, amount, txn_date
FROM transactions
WHERE type = 'Expense' AND amount BETWEEN 200 AND 1000;

-- 5. Pattern matching with LIKE (case-insensitive for ASCII in SQLite)
SELECT merchant, category, amount
FROM transactions
WHERE merchant LIKE 'S%' OR merchant LIKE '%ato';

-- 6. Not equal (!= or <>)
SELECT merchant, payment_mode, amount
FROM transactions
WHERE type = 'Expense' AND payment_mode != 'Cash';
