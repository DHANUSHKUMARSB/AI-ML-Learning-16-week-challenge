# Day 9 - Input Validation

VALID_CATEGORIES = ["Food", "Travel", "Shopping", "Bills", "Other"]


def get_non_empty_text(prompt):
    while True:
        val = input(prompt).strip()
        if len(val) > 0:
            return val
        print("Input cannot be empty. Please try again.")


def get_positive_amount(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            amt = float(raw)
            if amt <= 0:
                print("Amount must be greater than zero.")
                continue
            return amt
        except ValueError:
            print("Enter a valid number (e.g. 450 or 299.50).")


def get_valid_category():
    print("Allowed categories:", ", ".join(VALID_CATEGORIES))
    while True:
        cat = input("Enter category: ").strip().title()
        if cat in VALID_CATEGORIES:
            return cat
        print("Invalid category. Pick from the list above.")


if __name__ == "__main__":
    merchant = get_non_empty_text("Merchant name: ")
    category = get_valid_category()
    amount = get_positive_amount("Amount: ")
    print(f"\nValidated -> {merchant} | {category} | ₹{amount:.2f}")
