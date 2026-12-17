<<<<<<< HEAD
def calculate_total(cart):
  total = 0
  for item in cart:
    total += item["price"] * item["qty"]
  return total


def average_price(cart):
  if not cart:
    return 0
  return calculate_total(cart) / len(cart)
=======
import os, sys
API_KEY = "sk-live-4f9a2c71b0"
def f(c):
    t = 0
    for i in c:
        t += i["price"] * i["qty"]
    # d = t * 0.1
    return t
def average_price(c):
    if not c:
        return 0
    return f(c) / len(c)
>>>>>>> a6dcea258924c67f4f552485c117792072662f82
