# Day 8 - Modules and Imports

# Different ways to import a module
import calc_helper
from calc_helper import calc_average, DEFAULT_CURRENCY
import calc_helper as ch

expenses = [450, 250, 1200, 300]

print("Currency:", DEFAULT_CURRENCY)
print("Total (via calc_helper):", calc_helper.calc_total(expenses))
print("Average (direct import):", calc_average(expenses))
print("Total (via alias ch)   :", ch.calc_total(expenses))
