try:
    word = input("Eneter a word or phrase : ").strip().lower()
except ValueError:
    print("Enter a valid input (like a word or Phrase)")
cleaned = ""
reversed_text = ""
for char in word:
    if char.isalnum():
        cleaned+=char

reversed_text = cleaned[::-1]

if cleaned == reversed_text:
    print("This is a palindrome...")
else:
    print("It's not a palindrome...")
