# Write a program to accept a string and check whether it is a pangram 
# (contains all 26 alphabets at least once) using a for loop.

def is_pangram(s):
    s = s.lower() 
    alphabets = "abcdefghijklmnopqrstuvwxyz"
    
    for char in alphabets:
        if char not in s:
            print("The string is NOT a pangram")
            return
    print("The string is a pangram")

text = input("Enter a string to check if it is a pangram: ")
is_pangram(text)