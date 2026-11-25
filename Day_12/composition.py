# Day 12 - Composition ("has-a" relationship)

class CategoryLimit:
    def __init__(self, category, limit):
        self.category = category
        self.limit = limit
        self.spent = 0

    def add_spend(self, amount):
        self.spent += amount

    def status(self):
        if self.spent > self.limit:
            return f"EXCEEDED by ₹{self.spent - self.limit}"
        return f"₹{self.limit - self.spent} left"


class BudgetBook:
    # BudgetBook HAS-A collection of CategoryLimit objects
    def __init__(self, month):
        self.month = month
        self.limits = {}

    def set_limit(self, category, limit):
        self.limits[category] = CategoryLimit(category, limit)

    def record_expense(self, category, amount):
        if category not in self.limits:
            self.limits[category] = CategoryLimit(category, 2000)
        self.limits[category].add_spend(amount)

    def summary(self):
        print(f"=== Budget Summary ({self.month}) ===")
        for cat, obj in self.limits.items():
            print(f"{cat:<10}: spent ₹{obj.spent}/{obj.limit} -> {obj.status()}")


book = BudgetBook("November")
book.set_limit("Food", 3000)
book.set_limit("Travel", 1500)

book.record_expense("Food", 1200)
book.record_expense("Food", 2100)
book.record_expense("Travel", 600)
book.summary()
