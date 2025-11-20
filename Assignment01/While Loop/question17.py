# Write a program using a while loop to compute the sum of digits of a number until the result becomes a
# single-digit number (Digital root). Example: 9875 => 9+8+7+5=29 => 2+9=11 => 1+1=2

def digital_root():
    num = int(input("Enter a number: "))
    while num >= 10:
        sum_digits = 0
        temp = num
        while temp > 0:
            sum_digits += temp % 10
            temp //= 10
        num = sum_digits
    print("Digital root is:", num)

digital_root()