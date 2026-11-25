# Day 8 - Built-in random Module

import random

# Reproducible seed when testing
random.seed(42)

merchants = ["Swiggy", "Zomato", "Uber", "Amazon", "Rapido"]
categories = ["Food", "Travel", "Shopping"]

print("Random merchant :", random.choice(merchants))
print("2 sample merch  :", random.sample(merchants, 2))
print("Random amount   :", random.randint(100, 1500))
print("Random cashback :", round(random.uniform(5.0, 50.0), 2))

# Shuffling a copy of list
shuffled = merchants[:]
random.shuffle(shuffled)
print("Shuffled list   :", shuffled)
