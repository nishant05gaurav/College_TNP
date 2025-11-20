# Write a program to repeatedly accept a string from the user until the string entered is a palindrome.

def palindrome_input():
    while True:
        s = input("Enter a string: ")
        if s == s[::-1]:
            print("Palindrome entered:", s)
            break

palindrome_input()