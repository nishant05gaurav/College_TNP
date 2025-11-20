# Write a program using a for loop to display the sum of the series:
# 1^2 + 2^2 + 3^2 + ... + n^2

def sumOfSquares(value):
    total = 0
    for i in range(1, value + 1):
        total += i ** 2     # add the square of i
    print("The sum of the series is:", total)

value = int(input("Enter the value of n: "))

sumOfSquares(value)