# Name: Pankaj Kumar
# Roll No / ERP: RU-25-10947
# Unit: 1
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite

import math


def is_prime(n: int) -> bool:
  if n < 2:
    return False
  for i in range(2, int(math.isqrt(n)) + 1):
    if n % i == 0:
      return False
  return True


def prime_factors(n: int) -> list:
  factors = []
  d = 2
  temp = n
  while d * d <= temp:
    while temp % d == 0:
      factors.append(d)
      temp //= d
    d += 1
  if temp > 1:
    factors.append(temp)
  return factors


def is_armstrong(n: int) -> bool:
  if n < 0:
    return False
  digits = str(n)
  power = len(digits)
  return sum(int(d) ** power for d in digits) == n


def is_palindrome(n: int) -> bool:
  s = str(abs(n))
  return s == s[::-1]


def compute_gcd_lcm(a: int, b: int) -> tuple:
  x, y = abs(a), abs(b)
  while y != 0:
    x, y = y, x % y
  gcd = x
  lcm = (abs(a * b) // gcd) if gcd != 0 else 0
  return gcd, lcm


def print_numeric_pyramid(rows: int) -> None:
  for i in range(1, rows + 1):
    print("  " * (rows - i), end="")
    for j in range(1, i + 1):
      print(f"{j} ", end="")
    for j in range(i - 1, 0, -1):
      print(f"{j} ", end="")
    print()


def main():
  while True:
    print("\n=== Number Theory & Pattern Suite ===")
    print("1. Prime Check & Prime Factors")
    print("2. Armstrong & Palindrome Verification")
    print("3. GCD & LCM Calculation")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Module (Placeholder)")
    print("6. Exit")

    choice = input("Enter choice (1-6): ").strip()

    if choice == "1":
      try:
        num = int(input("Enter a positive integer: "))
        if num < 1:
          print("Please enter an integer >= 1.")
          continue
        print(f"Is {num} prime? -> {'Yes' if is_prime(num) else 'No'}")
        print(f"Prime factors: {prime_factors(num)}")
      except ValueError:
        print("Invalid input! Please enter a valid integer.")
        continue

    elif choice == "2":
      try:
        num = int(input("Enter an integer: "))
        print(
            f"Is {num} Armstrong? -> {'Yes' if is_armstrong(num) else 'No'}"
        )
        print(
            f"Is {num} Palindrome? -> {'Yes' if is_palindrome(num) else 'No'}"
        )
      except ValueError:
        print("Invalid input! Please enter a valid integer.")
        continue

    elif choice == "3":
      try:
        a = int(input("Enter first integer: "))
        b = int(input("Enter second integer: "))
        gcd, lcm = compute_gcd_lcm(a, b)
        print(f"GCD({a}, {b}) = {gcd}")
        print(f"LCM({a}, {b}) = {lcm}")
      except ValueError:
        print("Invalid input! Please enter valid integers.")
        continue

    elif choice == "4":
      try:
        rows = int(input("Enter number of rows (1-9): "))
        if rows < 1:
          print("Rows must be at least 1.")
          continue
        print_numeric_pyramid(rows)
      except ValueError:
        print("Invalid input! Please enter a valid integer.")
        continue

    elif choice == "5":
      # Placeholder for future feature
      pass
      print("This feature is reserved for a future update.")

    elif choice == "6":
      print("Exiting program. Goodbye!")
      break

    else:
      print("Invalid menu choice. Try again.")
      continue


if __name__ == "__main__":
  main()