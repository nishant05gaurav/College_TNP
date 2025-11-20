'''
Write a program that accepts a number from the user and prints whether it is a 
Strong number (sum of factorials of digits = number itself) using a for loop. 
Example: 145 => 1! + 4! + 5! = 145.
'''

def strongNumber(num):
    sum_fact = 0
    temp = num

    for digit in str(num):
        fact = 1
        for i in range(1, int(digit) + 1):
            fact *= i
        sum_fact += fact

    if sum_fact == temp:
        print(num, " is a Strong number")
    else:
        print(num, " is not a Strong number")


num = int(input("Enter a number to check whether it is a Strong number\n"))

strongNumber(num)