# Write a program that accepts a number from the user and prints whether it is 
# a Harshad number (number divisible by the sum of its digits) using a for loop.

def HarshadNumber(num):
    sum_digits = 0
    for digit in str(num):
        sum_digits += int(digit) 

    if num % sum_digits == 0:
        print(num, "is a Harshad number")
    else:
        print(num, "is NOT a Harshad number")

num = int(input("Enter a number to check whether it is a Harshad number: "))
HarshadNumber(num)