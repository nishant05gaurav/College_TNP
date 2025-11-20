# Write a program using a for loop to print all Armstrong numbers between 100 and 999. (Armstrong number:
# sum of cubes of digits equals the number itself. Example: 153 => 13+53+33 = 153).

def armstrong_numbers():
    for num in range(100, 1000):
        sum_cubes = 0
        temp = num
        for digit in str(num):
            sum_cubes += int(digit) ** 3
        if sum_cubes == num:
            print(num)

armstrong_numbers()