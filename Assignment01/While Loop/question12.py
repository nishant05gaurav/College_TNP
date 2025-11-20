# Write a program that continues to accept numbers from the user until the sum of digits of all numbers
# entered becomes greater than 100.

def sum_digits(num):
    total = 0
    while num > 0:
        total += num % 10
        num //= 10
    return total

def sum_digits_until_100():
    total_sum = 0
    while total_sum <= 100:
        num = int(input("Enter a number: "))
        total_sum += sum_digits(num)
        print("Current sum of digits:", total_sum)

sum_digits_until_100()