# Write a program using a while loop to accept a number and check if it is a Happy number. (A number is
# happy if repeatedly replacing it with the sum of squares of its digits eventually reaches 1). Example: 19 is a
# happy number.

def is_happy_number():
    num = int(input("Enter a number: "))
    seen = set()
    temp = num
    while temp != 1 and temp not in seen:
        seen.add(temp)
        sum_sq = 0
        while temp > 0:
            sum_sq += (temp % 10) ** 2
            temp //= 10
        temp = sum_sq
    if temp == 1:
        print(num, "is a Happy number")
    else:
        print(num, "is NOT a Happy number")

is_happy_number()
