# Write a program to check whether a number is even or odd.

def odd_even (num):
    if(num == -0):
        print("Invalid Number")
        pass
    else:
        if(num %2 == 0):
            print("It is an even number")
        else:
            print("It's an odd number")
        

num = int(input("Enter a number to check whether a number is even or odd\n"))

odd_even(num)