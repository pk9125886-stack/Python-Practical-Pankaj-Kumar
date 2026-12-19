# Name: Pankaj Kumar
# Roll No / ERP: RU-25-10947
# Unit: 3
# Question: 3.1 - Multi-Account Banking Application


class BankAccount:
  total_accounts = 0
  interest_rate = 0.04

  def __init__(self, acc_no: str, holder: str, initial_balance: float = 0.0):
    if not self.validate_account_number(acc_no):
      raise ValueError("Invalid account number format (must be 8-12 digits).")
    self._acc_no = acc_no
    self.holder = holder
    self.__balance = initial_balance
    self.history = [f"Account opened with balance: Rs. {initial_balance:.2f}"]
    BankAccount.total_accounts += 1

  @staticmethod
  def validate_account_number(acc_no: str) -> bool:
    return acc_no.isdigit() and 8 <= len(acc_no) <= 12

  @classmethod
  def update_interest_rate(cls, new_rate: float) -> None:
    cls.interest_rate = new_rate

  def get_balance(self) -> float:
    return self.__balance

  def deposit(self, amount: float) -> None:
    if amount <= 0:
      print("Deposit amount must be positive.")
      return
    self.__balance += amount
    self.history.append(
        f"Deposited Rs. {amount:.2f} | Bal: Rs. {self.__balance:.2f}"
    )

  def withdraw(self, amount: float) -> bool:
    if amount <= 0:
      print("Withdrawal amount must be positive.")
      return False
    if amount > self.__balance:
      print("Insufficient funds! Overdraft protection triggered.")
      return False
    self.__balance -= amount
    self.history.append(
        f"Withdrew Rs. {amount:.2f} | Bal: Rs. {self.__balance:.2f}"
    )
    return True

  def transfer(self, target_acc: "BankAccount", amount: float) -> None:
    if self.withdraw(amount):
      target_acc.deposit(amount)
      self.history.append(f"Transferred Rs. {amount:.2f} to {target_acc.holder}")
      target_acc.history.append(
          f"Received Rs. {amount:.2f} from {self.holder}"
      )

  def display_statement(self) -> None:
    print(
        f"\nAccount: {self._acc_no} | Holder: {self.holder} | Balance: Rs."
        f" {self.__balance:.2f}"
    )
    for entry in self.history:
      print("  -", entry)


def main():
  acc1 = BankAccount("100020001", "Pankaj Kumar", 15000.0)
  acc2 = BankAccount("100020002", "Rohan Verma", 5000.0)

  acc1.deposit(2500)
  acc1.transfer(acc2, 3000)
  acc2.withdraw(10000)  # Triggers overdraft protection

  BankAccount.update_interest_rate(0.05)
  print(f"Total Accounts: {BankAccount.total_accounts}")
  print(f"Updated Interest Rate: {BankAccount.interest_rate * 100:.1f}%")

  acc1.display_statement()
  acc2.display_statement()


if __name__ == "__main__":
  main()