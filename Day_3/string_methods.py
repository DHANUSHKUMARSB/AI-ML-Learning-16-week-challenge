# Day 3 - String Methods

raw_entry = "   upi-ZOMATO order #4521   "

print("strip():", repr(raw_entry.strip()))
print("lower():", raw_entry.strip().lower())
print("upper():", raw_entry.strip().upper())
print("title():", raw_entry.strip().title())

# replace() and split()
csv_line = "Swiggy, 450 , Food"
parts = csv_line.split(",")
print("Split parts:", parts)

cleaned_parts = [parts[0].strip(), parts[1].strip(), parts[2].strip()]
print("Joined back:", " | ".join(cleaned_parts))

# Searching and checking
sms = "Debited Rs.1200 at AMAZON on 24-Nov"
print("Starts with Debited?", sms.startswith("Debited"))
print("Index of AMAZON:", sms.find("AMAZON"))
print("Is '1200' digits?", "1200".isdigit())
print("Replace Rs. with ₹:", sms.replace("Rs.", "₹"))
