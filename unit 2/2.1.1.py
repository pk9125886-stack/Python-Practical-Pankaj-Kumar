# Name: Pankaj Kumar
# Roll No / ERP: RU-25-10947
# Unit: 2
# Question: 2.1 - Modular Retail Inventory & Billing System

import datetime
import billing_utils


def main():
  inventory = {
      "P101": {
          "name": "Wireless Mouse",
          "price": 650.0,
          "stock": 20,
          "category": "Electronics",
      },
      "P102": {
          "name": "Mechanical Keyboard",
          "price": 2400.0,
          "stock": 10,
          "category": "Electronics",
      },
      "P103": {
          "name": "Notebook Pack",
          "price": 320.0,
          "stock": 50,
          "category": "Stationery",
      },
      "P104": {
          "name": "Coffee Mug",
          "price": 250.0,
          "stock": 30,
          "category": "Lifestyle",
      },
      "P105": {
          "name": "USB-C Hub",
          "price": 1200.0,
          "stock": 15,
          "category": "Electronics",
      },
  }
  promo_categories = {"Electronics", "Apparel"}

  # Sample cart: (product_code, quantity)
  cart = [("P101", 2), ("P102", 1), ("P103", 3)]
  purchased_categories = set()
  subtotal = 0.0

  print("\n================ RETAIL INVOICE ================")
  print(f"Timestamp: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
  print("-" * 48)
  print(f"{'Item':<22} {'Qty':<5} {'Price':<9} {'Total':<9}")

  for code, qty in cart:
    if code in inventory and inventory[code]["stock"] >= qty:
      item = inventory[code]
      line_total = item["price"] * qty
      subtotal += line_total
      item["stock"] -= qty
      purchased_categories.add(item["category"])
      print(
          f"{item['name']:<22} {qty:<5} {item['price']:<9.2f} {line_total:<9.2f}"
      )

  discount = billing_utils.calculate_discount(subtotal)
  taxable = subtotal - discount
  gst = billing_utils.calculate_gst(taxable)
  grand_total = billing_utils.round_total(taxable + gst)

  print("-" * 48)
  print(f"Subtotal           : Rs. {subtotal:.2f}")
  print(f"Discount           : Rs. {discount:.2f}")
  print(f"GST (18%)          : Rs. {gst:.2f}")
  print(f"Grand Total (Ceil) : Rs. {grand_total:.2f}")
  print("-" * 48)
  print(f"Purchased Categories : {purchased_categories}")
  print(f"Promo Matches        : {purchased_categories & promo_categories}")
  print(f"Non-Promo Categories : {purchased_categories - promo_categories}")


if __name__ == "__main__":
  main()