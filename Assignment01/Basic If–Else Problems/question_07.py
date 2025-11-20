# Write a program to check if a number is divisible by 5.

def IsDivFive (num):
    if(num % 5 == 0):
        print("It's divisible by 5")
    else:
        print("It's not divisible by 5")
    
num = int(input("Enter a number to check if a number is divisible by 5"))

IsDivFive(num)

'''
try:
    num = int(input("Enter a number to check whether it's divisible by 5 or not"))
    IsDivFive(num)
except ValueError:
    print("Please enter a valid number")
'''