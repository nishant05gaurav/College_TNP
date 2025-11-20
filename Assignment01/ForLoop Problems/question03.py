# Write a program to display all numbers from 1 to 500 that are divisible by 3, but the sum of their digits
# should not exceed 10.

def divisible_by_3_sum_digits():
    for num in range(1, 501):
        if num % 3 == 0:
            sum_digits = 0
            for digit in str(num):
                sum_digits += int(digit)
            if sum_digits <= 10:
                print(num, end=" ")
    print()

divisible_by_3_sum_digits()