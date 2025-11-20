# Write a program using a while loop to generate the Collatz sequence for a given number. (Rule: If n is even
# => n/2, if odd => 3n+1. Continue until n=1).

def collatz_sequence():
    n = int(input("Enter a number: "))
    while n != 1:
        print(n, end=" -> ")
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
    print(1)

collatz_sequence()