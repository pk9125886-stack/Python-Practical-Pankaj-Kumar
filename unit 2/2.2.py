# Name: Pankaj Kumar
# Roll No / ERP: RU-25-10947
# Unit: 2
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

TOTAL_OPERATIONS = 0


def track_op(count: int = 1):
  global TOTAL_OPERATIONS
  TOTAL_OPERATIONS += count


def fibonacci(n: int) -> int:
  track_op()
  if n <= 1:
    return n
  return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n: int) -> int:
  track_op()
  if n <= 1:
    return 1
  return n * factorial(n - 1)


def recursive_sum(lst: list) -> int:
  track_op()
  if not lst:
    return 0
  return lst[0] + recursive_sum(lst[1:])


def binary_search(arr: list, target: int, low: int = 0, high: int = None) -> int:
  track_op()
  if high is None:
    high = len(arr) - 1
  if low > high:
    return -1
  mid = (low + high) // 2
  if arr[mid] == target:
    return mid
  elif arr[mid] > target:
    return binary_search(arr, target, low, mid - 1)
  return binary_search(arr, target, mid + 1, high)


def transform_pipeline(data: list, discount_rate: float = 0.10) -> dict:
  track_op()
  non_negative = list(filter(lambda x: x >= 0, data))
  evens = list(filter(lambda x: x % 2 == 0, non_negative))
  squared = list(map(lambda x: x**2, evens))
  discounted = list(
      map(lambda x: round(x * (1 - discount_rate), 2), non_negative)
  )
  return {
      "cleaned": non_negative,
      "evens": evens,
      "squared_evens": squared,
      "discounted": discounted,
  }


def main():
  sample_data = [-5, 10, 3, -2, 8, 15, 4, 20]
  print("Fibonacci(6):", fibonacci(6))
  print("Factorial(5):", factorial(5))
  print("Recursive Sum:", recursive_sum([10, 20, 30, 40]))
  sorted_arr = sorted([10, 3, 8, 15, 4, 20])
  print("Sorted Array:", sorted_arr)
  print("Binary Search for 15 -> index:", binary_search(sorted_arr, 15))

  result = transform_pipeline(data=sample_data, discount_rate=0.15)
  print("\n--- Pipeline Results ---")
  for k, v in result.items():
    print(f"{k}: {v}")
  print(f"\nTotal Global Operations Tracked: {TOTAL_OPERATIONS}")


if __name__ == "__main__":
  main()