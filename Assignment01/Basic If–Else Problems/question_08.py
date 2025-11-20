# Write a program to determine whether a given number is a single-digit, two-digit, or more than two-digit number.

def DigitChecking(num):
    # Converting the negative to positive
    num = abs(num)  
    if(num < 10):
        print("Single Digit")
    elif(num < 100):
        print("Double Digit")
    else:
        print("More than two digit")

num = int(input("Enter a number to determine whether a given number is a single-digit, two-digit, or more than two-digit number"))

DigitChecking(num)