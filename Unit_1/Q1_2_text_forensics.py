# Name: Abhinav Sinha
# Roll Number: RU-25-10045
# Unit: 1
# Question Number: 1.2
# Text Forensics and Password Policy Auditor

text = input("Enter a paragraph: ")
password = input("Enter a password to check: ")

words = text.split()
sentences = text.count(".") + text.count("!") + text.count("?")

upper = lower = digits = special = spaces = 0
for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

palindrome_words = []
reversed_words = []
for word in words:
    clean = word.strip(".,!?;:").lower()
    if len(clean) > 1 and clean == clean[::-1]:
        palindrome_words.append(clean)
    reversed_words.append(word[::-1])

print("\n--- TEXT REPORT ---")
print("Word count:", len(words))
print("Sentence count:", sentences)
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)
print("Palindrome words:", palindrome_words)
print("Reversed words:", reversed_words)

# Simple masking of the middle characters of a word
if len(text) > 4:
    masked = text[:2] + "*" * (len(text) - 4) + text[-2:]
else:
    masked = "*" * len(text)
print("Masked preview:", masked)

rules = [
    len(password) >= 10,
    any(ch.isupper() for ch in password) and any(ch.islower() for ch in password),
    any(ch.isdigit() for ch in password),
    any(not ch.isalnum() and not ch.isspace() for ch in password),
    " " not in password
]
print("\n--- PASSWORD REPORT ---")
for i, rule in enumerate(rules, 1):
    print("Rule", i, ":", "Passed" if rule else "Failed")
score = sum(rules)
print("Password strength:", score, "/ 5")
