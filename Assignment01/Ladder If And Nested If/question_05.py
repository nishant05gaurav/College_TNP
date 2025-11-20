# Write a program to check if a character is uppercase, lowercase, digit, or special symbol.

def characterCheck(ch):
    if ch.isupper():
        return "Uppercase Letter"
    elif ch.islower():
        return "Lowercase Letter"
    elif ch.isdigit():
        return "Digit"
    else:
        return "Special Symbol"

ch = input("Enter a single character: ")
if len(ch) != 1:
    print("Please enter exactly one character")
else:
    print("The character is:", characterCheck(ch))