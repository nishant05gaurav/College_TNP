# Write a program to find whether the entered number is a multiple of both 3 and 7.

def Mult_three_seven (num):
    if(num % 3 == 0 and num % 7 == 0):
        print(f"{num} is a multiple of both 3 and 7")
    else:
        print(f"{num} is not multiple of both 3 and 7")
    
num = int(input("Enter a number to  check if it is a multiple of both 3 and 7"))

Mult_three_seven(num)