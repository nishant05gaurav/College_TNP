# Write a program using a while loop to check whether a number is a Duck number
# (a number containing zero but not starting with zero, e.g., 202, 1203)

def is_duck_number():
    num = int(input("Enter a number: "))
    if str(num)[0] == '0':
        print(num, "is not a Duck number")
        return
    temp = num
    while temp > 0:
        if temp % 10 == 0:
            print(num, "is a Duck number")
            return
        temp //= 10
    print(num, "is not a Duck number")

is_duck_number()