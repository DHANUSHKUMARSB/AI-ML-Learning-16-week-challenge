-- Day 14 Practical Task - SQL Expense Database (SQLite)

DROP TABLE IF EXISTS transactions;
DROP TABLE IF EXISTS budgets;

-- Budgets table for monthly category limits
CREATE TABLE budgets (
    category TEXT PRIMARY KEY,
    monthly_limit REAL NOT NULL
);

-- Main transactions table
CREATE TABLE transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    type TEXT NOT NULL CHECK (type IN ('Income', 'Expense')),
    category TEXT NOT NULL,
    merchant TEXT NOT NULL,
    amount REAL NOT NULL CHECK (amount > 0),
    payment_mode TEXT NOT NULL,
    txn_date TEXT NOT NULL
);

-- Seed category budgets
INSERT INTO budgets (category, monthly_limit)
VALUES
    ('Housing', 9000),
    ('Food', 3000),
    ('Travel', 1500),
    ('Shopping', 2500),
    ('Entertainment', 1000);

-- Seed November 2026 transactions
INSERT INTO transactions (type, category, merchant, amount, payment_mode, txn_date)
VALUES
    ('Income', 'Salary', 'TechCorp', 35000, 'Bank', '2026-11-01'),
    ('Income', 'Freelance', 'Client Project', 5000, 'Bank', '2026-11-08'),
    ('Expense', 'Housing', 'House Rent', 8500, 'Bank', '2026-11-02'),
    ('Expense', 'Food', 'Swiggy', 450, 'UPI', '2026-11-04'),
    ('Expense', 'Travel', 'Uber', 260, 'UPI', '2026-11-05'),
    ('Expense', 'Shopping', 'Amazon', 1499, 'Card', '2026-11-07'),
    ('Expense', 'Food', 'Zomato', 380, 'UPI', '2026-11-10'),
    ('Expense', 'Travel', 'Rapido', 140, 'UPI', '2026-11-12'),
    ('Expense', 'Entertainment', 'Netflix', 499, 'Card', '2026-11-15'),
    ('Expense', 'Food', 'A2B Tiffin', 220, 'Cash', '2026-11-18'),
    ('Expense', 'Shopping', 'Flipkart', 850, 'UPI', '2026-11-21');

-- Practical Report 1: Recent 5 transactions
SELECT txn_date, type, category, merchant, amount
FROM transactions
ORDER BY txn_date DESC, id DESC
LIMIT 5;

-- Practical Report 2: Spending vs Budget per category
SELECT
    b.category,
    b.monthly_limit,
    COALESCE(SUM(t.amount), 0) AS spent,
    b.monthly_limit - COALESCE(SUM(t.amount), 0) AS remaining
FROM budgets b
LEFT JOIN transactions t
    ON b.category = t.category AND t.type = 'Expense'
GROUP BY b.category, b.monthly_limit
ORDER BY spent DESC;
