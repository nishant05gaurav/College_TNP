# Write a program to check whether a number is positive, negative, or zero.

def pos_neg_zero(num):
    if(num == 0):
        print("It is zero")
    elif (num > 0):
        print("It's a positive number")
    else:
        print("It's a negative number")
        

num = int(input("Enter a number to check whether it is positive, negative or zero\n"))

pos_neg_zero(num)