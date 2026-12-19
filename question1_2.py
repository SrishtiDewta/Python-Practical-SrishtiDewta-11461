# Program: Policy Auditor
# Strings, Slicing, Methods and Conditional Logic

# Accept paragraph and password
paragraph = input("Enter a multi-word paragraph: ")
password = input("Enter a candidate password: ")

print("\n========== POLICY AUDIT REPORT ==========")

# 1. Word and Sentence Count
words = paragraph.split()
sentences = paragraph.count('.') + paragraph.count('!') + paragraph.count('?')

print("\nTotal Words:", len(words))
print("Total Sentences:", sentences)
print("Total Characters:", len(paragraph))

# 2. Character Breakdown
uppercase = 0
lowercase = 0
digits = 0
special = 0
spaces = 0

for ch in paragraph:
    if ch.isupper():
        uppercase += 1
    elif ch.islower():
        lowercase += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("\n--- Character Breakdown ---")
print("Uppercase Letters:", uppercase)
print("Lowercase Letters:", lowercase)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# 3. Palindrome Words
print("\n--- Palindrome Words ---")

palindrome_words = []

for word in words:
    clean_word = word.strip(".,!?;:").lower()

    if len(clean_word) > 1 and clean_word == clean_word[::-1]:
        palindrome_words.append(clean_word)

if palindrome_words:
    print("Palindrome Words:", palindrome_words)
else:
    print("No palindrome words found.")

# 4. Reverse Words
print("\n--- Reversed Words ---")

reversed_words = [word[::-1] for word in words]
print(" ".join(reversed_words))

# 5. Masked Preview
print("\n--- Masked Preview ---")

# Mask email-like text
email = input("Enter email for masking: ")

if "@" in email:
    parts = email.split("@")
    username = parts[0]
    domain = parts[1]

    if len(username) > 2:
        masked_email = username[:2] + "*" * (len(username) - 2)
    else:
        masked_email = "*" * len(username)

    print("Masked Email:", masked_email + "@" + domain)
else:
    print("Invalid email format.")

# 6. Password Security Audit
print("\n--- Password Security Audit ---")

score = 0

# Rule 1: Minimum length
if len(password) >= 10:
    print("Length >= 10: Passed")
    score += 1
else:
    print("Length >= 10: Failed")

# Rule 2: Mixed case
if any(ch.isupper() for ch in password) and any(ch.islower() for ch in password):
    print("Mixed Case: Passed")
    score += 1
else:
    print("Mixed Case: Failed")

# Rule 3: Contains digit
if any(ch.isdigit() for ch in password):
    print("Contains Digit: Passed")
    score += 1
else:
    print("Contains Digit: Failed")

# Rule 4: Contains special symbol
if any(not ch.isalnum() and not ch.isspace() for ch in password):
    print("Special Symbol: Passed")
    score += 1
else:
    print("Special Symbol: Failed")

# Rule 5: No spaces
if not any(ch.isspace() for ch in password):
    print("No Spaces: Passed")
    score += 1
else:
    print("No Spaces: Failed")

# Final Strength
print("\nPassword Strength Score:", score, "/5")

if score == 5:
    print("Strength: Strong")
elif score >= 3:
    print("Strength: Moderate")
else:
    print("Strength: Weak")

print("\n========== AUDIT COMPLETED ==========")