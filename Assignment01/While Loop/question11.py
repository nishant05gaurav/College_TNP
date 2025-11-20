# Write a program using a while loop to find the reverse of a number and check if the reversed number is
# prime. Example: Input = 73 → Reverse = 37 → Prime

def is_prime(num):
    if num < 2:
        return False
    i = 2
    while i * i <= num:
        if num % i == 0:
            return False
        i += 1
    return True

def reverse_and_check_prime():
    num = int(input("Enter a number: "))
    rev = 0
    temp = num
    while temp > 0:
        rev = rev * 10 + temp % 10
        temp //= 10
    print("Reversed number:", rev)
    if is_prime(rev):
        print(rev, "is a prime number")
    else:
        print(rev, "is not a prime number")

reverse_and_check_prime()