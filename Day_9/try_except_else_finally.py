# Day 9 - try / except / else / finally

def divide_budget(budget, days):
    try:
        budget_num = float(budget)
        days_num = int(days)
        daily = budget_num / days_num
    except ValueError:
        print("Error: Please provide valid numbers.")
    except ZeroDivisionError:
        print("Error: Days must be greater than zero.")
    else:
        # Runs only when NO exception happened in try
        print(f"Daily budget allowed: ₹{daily:.2f}")
    finally:
        # Always runs whether error happened or not
        print("Budget calculation attempt finished.\n")


divide_budget("6000", "30")
divide_budget("6000", "0")
divide_budget("abc", "30")
