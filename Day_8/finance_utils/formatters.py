# Formatting helper module inside finance_utils package

def format_inr(amount):
    return f"₹{amount:,.2f}"


def mask_upi(upi_id):
    if "@" not in upi_id:
        return upi_id
    name, bank = upi_id.split("@", 1)
    if len(name) <= 2:
        return f"**@{bank}"
    return f"{name[:2]}***@{bank}"
