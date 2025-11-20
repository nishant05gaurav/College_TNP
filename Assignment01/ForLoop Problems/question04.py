# Write a program using a for loop to print a pyramid of stars (*) of height n. Example for n=4:
#    *
#   ***
#  *****
# *******

def star_pyramid(n):
    for i in range(1, n + 1):
        print(" " * (n - i), end="")
        print("*" * (2 * i - 1))

height = int(input("Enter the height of the pyramid: "))
star_pyramid(height)