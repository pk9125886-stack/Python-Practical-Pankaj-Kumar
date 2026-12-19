# Name: Pankaj Kumar
# Roll No / ERP: RU-25-10947
# Unit: 2
# Question: 2.1 - Custom Module (billing_utils.py)

import math


def calculate_discount(subtotal: float) -> float:
  if subtotal >= 5000:
    return subtotal * 0.15
  elif subtotal >= 2000:
    return subtotal * 0.10
  elif subtotal >= 1000:
    return subtotal * 0.05
  return 0.0


def calculate_gst(amount: float, rate: float = 0.18) -> float:
  return round(amount * rate, 2)


def round_total(amount: float) -> float:
  return float(math.ceil(amount))