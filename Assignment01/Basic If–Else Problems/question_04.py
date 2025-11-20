# Write a program to find the greatest of two numbers.

def GreatestOfTwo (num1, num2):
    if(num1> num2):
        print(f'The first number {num1} is greater than {num2}')
    else:
        print(f'The second number {num2} is greater than {num1}')
        
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

GreatestOfTwo(num1, num2)