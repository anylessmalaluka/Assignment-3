import re

text = "Contact us at test@example.com or support@domain.org."
date = "2025-09-16"
sentence = "I like cats. Cats are cute."

# Extract emails
emails = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}", text)
print("Emails:", emails)

# Validate date
if re.match(r"^\d{4}-\d{2}-\d{2}$", date):
    print("Valid date format")
else:
    print("Invalid date format")

# Replace word
new_sentence = re.sub(r"\bcats\b", "dogs", sentence, flags=re.IGNORECASE)
print("Replaced:", new_sentence)

# Split by non-alphanumeric
parts = re.split(r"\W+", "Hello, world! Python-3_rocks.")
print("Split:", parts)