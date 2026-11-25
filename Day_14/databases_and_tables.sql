-- Day 14 - Databases and Tables (SQLite)

-- Create an expenses table if it doesn't exist yet
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    merchant TEXT NOT NULL,
    category TEXT NOT NULL,
    amount REAL NOT NULL,
    payment_mode TEXT DEFAULT 'UPI',
    txn_date TEXT NOT NULL
);

-- Insert a few sample transactions
INSERT INTO expenses (merchant, category, amount, payment_mode, txn_date)
VALUES
    ('Swiggy', 'Food', 450, 'UPI', '2026-11-20'),
    ('Uber', 'Travel', 230, 'UPI', '2026-11-21'),
    ('Amazon', 'Shopping', 1200, 'Card', '2026-11-22'),
    ('Zomato', 'Food', 320, 'UPI', '2026-11-23');

-- Check table columns in SQLite
PRAGMA table_info(expenses);

-- View everything inserted
SELECT * FROM expenses;
