# Day 8 - Built-in datetime Module

from datetime import date, datetime, timedelta

today = date.today()
now = datetime.now()

print("Today's date:", today)
print("Formatted   :", now.strftime("%d-%b-%Y %I:%M %p"))

# Parsing a date string from transaction log
raw_date = "2026-11-15"
parsed_date = datetime.strptime(raw_date, "%Y-%m-%d").date()
days_ago = (today - parsed_date).days
print(f"Transaction date: {parsed_date} ({days_ago} days ago)")

# Adding days for credit card due date
bill_date = date(2026, 11, 1)
due_date = bill_date + timedelta(days=20)
print("Bill date:", bill_date, "| Due date:", due_date)
