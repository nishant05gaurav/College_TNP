# Write a program using a for loop to print all twin primes between 1 and 100.
# (Twin primes: pairs of prime numbers with a difference of 2, e.g., (3,5), (11,13)).

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def twin_primes(limit):
    for num in range(2, limit - 1):
        if is_prime(num) and is_prime(num + 2):
            print(f"({num}, {num + 2})")

twin_primes(100)