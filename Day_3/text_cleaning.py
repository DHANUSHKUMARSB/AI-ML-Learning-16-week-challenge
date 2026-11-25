# Day 3 - Text Cleaning

messy_note = "   UPI//SWIGGY**food   rs. 450.00  !! "

# Step by step cleaning
step1 = messy_note.strip().lower()
step2 = step1.replace("upi//", "")
step3 = step2.replace("**", " ")
step4 = step3.replace("rs.", "")
step5 = step4.replace("!", "")

# Collapse extra internal spaces using split() + join()
cleaned = " ".join(step5.split())
print("Raw    :", repr(messy_note))
print("Cleaned:", repr(cleaned))

# Cleaning a phone / UPI tag
raw_phone = " +91 98765-43210 "
digits_only = raw_phone.strip().replace("+91", "").replace("-", "").replace(" ", "")
print("Clean phone:", digits_only)
