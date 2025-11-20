# Write a program using a while loop to accept a number and check whether it is a Kaprekar number.
# (Kaprekar number: if square of the number can be split into two parts whose sum equals the number.
# Example: 452=2025 => 20+25=45).

def kaprekar_number():
    num = int(input("Enter a number: "))
    sq = str(num ** 2)
    for i in range(1, len(sq)):
        left = int(sq[:i])
        right = int(sq[i:])
        if right > 0 and left + right == num:
            print(num, "is a Kaprekar number")
            return
    if num == 1:
        print(num, "is a Kaprekar number")
    else:
        print(num, "is NOT a Kaprekar number")

kaprekar_number()