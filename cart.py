def calculate_total(cart):
  total = 0
  for item in cart:
    total += item["price"] * item["qty"]
  return total


def average_price(cart):
  if not cart:
    return 0
  return calculate_total(cart) / len(cart)