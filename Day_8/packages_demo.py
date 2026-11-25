# Day 8 - Packages Demo

from finance_utils import add_gst, format_inr
from finance_utils.tax_calc import split_bill
from finance_utils.formatters import mask_upi

bill = 1500
with_gst = add_gst(bill)
per_person = split_bill(with_gst, 3)

print("Base bill   :", format_inr(bill))
print("With 18% GST:", format_inr(with_gst))
print("Per person  :", format_inr(per_person))
print("Paid via    :", mask_upi("dhanush@oksbi"))
