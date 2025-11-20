# Write a program using a while loop to find the largest prime factor of a given number.

def largest_prime_factor():
    num = int(input("Enter a number: "))
    i = 2
    largest = 1
    while i <= num:
        if num % i == 0:
            largest = i
            num //= i
        else:
            i += 1
    print("Largest prime factor is:", largest)

largest_prime_factor()