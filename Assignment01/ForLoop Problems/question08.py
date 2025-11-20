# Write a program to generate Pascal’s Triangle up to n rows using a for loop.

def pascal_triangle(n):
    for i in range(n):
        num = 1
        print(" " * (n - i - 1), end="")
        for j in range(i + 1):
            print(num, end=" ")
            num = num * (i - j) // (j + 1)
        print()  

n = int(input("Enter number of rows for Pascal's Triangle: "))

pascal_triangle(n)