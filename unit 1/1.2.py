# Name: Pankaj Kumar
# Roll No / ERP: RU-25-10947
# Unit: 1
# Question: 1.2 - Text Forensics & Password Policy Auditor

import re


def mask_sensitive_info(text: str) -> str:
  # Mask email addresses
  text = re.sub(
      r"([a-zA-Z0-9._%+-])[a-zA-Z0-9._%+-]*(@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})",
      r"\1***\2",
      text,
  )
  # Mask 10-digit phone numbers
  text = re.sub(r"\b(\d{2})\d{6}(\d{2})\b", r"\1******\2", text)
  return text


def analyze_paragraph(paragraph: str) -> None:
  words = paragraph.split()
  sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

  upper = sum(1 for c in paragraph if c.isupper())
  lower = sum(1 for c in paragraph if c.islower())
  digits = sum(1 for c in paragraph if c.isdigit())
  spaces = sum(1 for c in paragraph if c.isspace())
  special = len(paragraph) - (upper + lower + digits + spaces)

  clean_words = [re.sub(r"[^a-zA-Z0-9]", "", w) for w in words]
  palindromes = [
      w for w in clean_words if len(w) > 1 and w.lower() == w.lower()[::-1]
  ]
  reversed_words = [w[::-1] for w in words]

  print("\n--- Text Forensics Report ---")
  print(f"Word Count     : {len(words)}")
  print(f"Sentence Count : {len(sentences)}")
  print(
      f"Character Breakdown -> Upper: {upper}, Lower: {lower}, Digits:"
      f" {digits}, Spaces: {spaces}, Special: {special}"
  )
  print(f"Palindrome Words: {palindromes if palindromes else 'None'}")
  print(f"Reversed Words  : {' '.join(reversed_words)}")
  print(f"Masked Preview  : {mask_sensitive_info(paragraph)}")


def audit_password(password: str) -> None:
  rules = {
      "Length >= 10": len(password) >= 10,
      "Mixed Case (Upper & Lower)": (
          any(c.isupper() for c in password)
          and any(c.islower() for c in password)
      ),
      "Contains Digit": any(c.isdigit() for c in password),
      "Contains Special Symbol": any(
          not c.isalnum() and not c.isspace() for c in password
      ),
      "No Spaces": not any(c.isspace() for c in password),
  }

  score = sum(rules.values())
  print("\n--- Password Policy Audit ---")
  for rule, passed in rules.items():
    print(f"[{'PASS' if passed else 'FAIL'}] {rule}")
  print(f"Password Strength Score: {score} / 5")


def main():
  paragraph = input("Enter a multi-word paragraph: ").strip()
  password = input("Enter candidate password: ")
  analyze_paragraph(paragraph)
  audit_password(password)


if __name__ == "__main__":
  main()