-- Day 14 - Final SQL Assessment (Multi-Table Joins, GROUP BY, Aggregates, Aliases)

DROP TABLE IF EXISTS transactions;
DROP TABLE IF EXISTS accounts;
DROP TABLE IF EXISTS categories;
DROP TABLE IF EXISTS users;

-- 1. Users table
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    city TEXT NOT NULL
);

-- 2. Bank accounts table (linked to users)
CREATE TABLE accounts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    bank_name TEXT NOT NULL,
    account_type TEXT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- 3. Categories table with monthly budget limit
CREATE TABLE categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_name TEXT NOT NULL UNIQUE,
    budget_limit REAL NOT NULL
);

-- 4. Transactions table (joins users, accounts, and categories)
CREATE TABLE transactions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    account_id INTEGER NOT NULL,
    category_id INTEGER NOT NULL,
    merchant TEXT NOT NULL,
    type TEXT NOT NULL CHECK (type IN ('Income', 'Expense')),
    amount REAL NOT NULL CHECK (amount > 0),
    payment_mode TEXT NOT NULL,
    txn_date TEXT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (account_id) REFERENCES accounts(id),
    FOREIGN KEY (category_id) REFERENCES categories(id)
);

-- Seed data
INSERT INTO users (name, city) VALUES
    ('Dhanush', 'Bengaluru'),
    ('Karthik', 'Chennai'),
    ('Priya', 'Hyderabad'),
    ('Ananya', 'Pune'); -- kept with 0 transactions to test LEFT JOIN

INSERT INTO accounts (user_id, bank_name, account_type) VALUES
    (1, 'SBI', 'Savings'),
    (1, 'HDFC', 'Credit'),
    (2, 'ICICI', 'Savings'),
    (3, 'SBI', 'Salary'),
    (4, 'Axis', 'Savings');

INSERT INTO categories (category_name, budget_limit) VALUES
    ('Salary', 0),
    ('Freelance', 0),
    ('Food', 1000),
    ('Travel', 800),
    ('Shopping', 1500),
    ('Housing', 9000);

INSERT INTO transactions (user_id, account_id, category_id, merchant, type, amount, payment_mode, txn_date) VALUES
    (1, 1, 1, 'TechCorp', 'Income', 35000, 'Bank', '2026-11-01'),
    (1, 1, 2, 'Client Work', 'Income', 5000, 'Bank', '2026-11-06'),
    (1, 1, 6, 'Landlord', 'Expense', 8500, 'Bank', '2026-11-02'),
    (1, 1, 3, 'Swiggy', 'Expense', 650, 'UPI', '2026-11-05'),
    (1, 2, 3, 'Zomato', 'Expense', 520, 'Card', '2026-11-10'),
    (1, 2, 5, 'Amazon', 'Expense', 1800, 'Card', '2026-11-12'),
    (2, 3, 1, 'Infosys', 'Income', 28000, 'Bank', '2026-11-01'),
    (2, 3, 4, 'Uber', 'Expense', 450, 'UPI', '2026-11-04'),
    (2, 3, 4, 'RedBus', 'Expense', 600, 'UPI', '2026-11-09'),
    (2, 3, 3, 'Dominos', 'Expense', 480, 'UPI', '2026-11-14'),
    (3, 4, 1, 'Startup Inc', 'Income', 42000, 'Bank', '2026-11-01'),
    (3, 4, 5, 'Myntra', 'Expense', 2400, 'UPI', '2026-11-08'),
    (3, 4, 3, 'Swiggy', 'Expense', 390, 'UPI', '2026-11-15');


-- ==========================================================
-- Q1. Income, Expenses, and Net Balance per User (INNER JOIN + CASE + GROUP BY)
-- ==========================================================
SELECT
    u.name,
    u.city,
    SUM(CASE WHEN t.type = 'Income' THEN t.amount ELSE 0 END) AS total_income,
    SUM(CASE WHEN t.type = 'Expense' THEN t.amount ELSE 0 END) AS total_expenses,
    SUM(CASE
        WHEN t.type = 'Income' THEN t.amount
        WHEN t.type = 'Expense' THEN -t.amount
        ELSE 0
    END) AS net_balance
FROM users u
INNER JOIN transactions t
    ON u.id = t.user_id
GROUP BY u.id, u.name, u.city
ORDER BY net_balance DESC;


-- ==========================================================
-- Q2. 3-Table Join: Spending summary per User & Bank Account
-- ==========================================================
SELECT
    u.name AS account_holder,
    a.bank_name,
    a.account_type,
    COUNT(t.id) AS total_txns,
    SUM(CASE WHEN t.type = 'Expense' THEN t.amount ELSE 0 END) AS total_spent
FROM users u
INNER JOIN accounts a
    ON u.id = a.user_id
LEFT JOIN transactions t
    ON a.id = t.account_id
GROUP BY u.id, u.name, a.id, a.bank_name, a.account_type
ORDER BY total_spent DESC;


-- ==========================================================
-- Q3. 4-Table Join: Recent detailed expense ledger (WHERE + ORDER BY + LIMIT)
-- ==========================================================
SELECT
    t.txn_date,
    u.name AS user_name,
    a.bank_name,
    c.category_name,
    t.merchant,
    t.payment_mode,
    t.amount
FROM transactions t
INNER JOIN users u
    ON t.user_id = u.id
INNER JOIN accounts a
    ON t.account_id = a.id
INNER JOIN categories c
    ON t.category_id = c.id
WHERE t.type = 'Expense'
ORDER BY t.txn_date DESC, t.amount DESC
LIMIT 6;


-- ==========================================================
-- Q4. LEFT JOIN: Show ALL users including those with 0 transactions
-- ==========================================================
SELECT
    u.name,
    COUNT(t.id) AS txn_count,
    COALESCE(SUM(CASE WHEN t.type = 'Expense' THEN t.amount ELSE 0 END), 0) AS total_spent
FROM users u
LEFT JOIN transactions t
    ON u.id = t.user_id
GROUP BY u.id, u.name
ORDER BY total_spent DESC;


-- ==========================================================
-- Q5. Multi-Table Join + HAVING: Users who exceeded category budget
-- ==========================================================
SELECT
    u.name,
    c.category_name,
    c.budget_limit,
    SUM(t.amount) AS actual_spent,
    SUM(t.amount) - c.budget_limit AS over_by
FROM transactions t
INNER JOIN users u
    ON t.user_id = u.id
INNER JOIN categories c
    ON t.category_id = c.id
WHERE t.type = 'Expense'
GROUP BY u.id, u.name, c.id, c.category_name, c.budget_limit
HAVING SUM(t.amount) > c.budget_limit
ORDER BY over_by DESC;


-- ==========================================================
-- Q6. Category-level stats across all users (COUNT, SUM, AVG, MAX)
-- ==========================================================
SELECT
    c.category_name,
    COUNT(t.id) AS expense_count,
    COALESCE(SUM(t.amount), 0) AS total_spent,
    ROUND(COALESCE(AVG(t.amount), 0), 2) AS avg_txn,
    COALESCE(MAX(t.amount), 0) AS highest_txn
FROM categories c
LEFT JOIN transactions t
    ON c.id = t.category_id AND t.type = 'Expense'
WHERE c.category_name NOT IN ('Salary', 'Freelance')
GROUP BY c.id, c.category_name
ORDER BY total_spent DESC;
