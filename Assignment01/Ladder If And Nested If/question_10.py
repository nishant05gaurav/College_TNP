#  Write a program to display the smallest number among three using instead if

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a < b:      
    if a < c:         
        smallest = a
    else:
        smallest = c
else:               
    if b < c:      
        smallest = b
    else:
        smallest = c

print("The smallest number is:", smallest)