# Write a program to classify a person based on age: Child (<13), Teenager (13-19), Adult (20-59), Senior (60+).

def personAge (age):
    if(age < 13):
        print("You're a child")
    elif(age  >= 13 and age <= 19):
        print("You're a teenager")
    elif(age >= 20  and age <= 59):
        print("You're an adult")
    else:
        print("You're a senior")
    
age = int(input("Enter you age to check whether you're a child, teenager, adult or a senior"))
personAge(age)