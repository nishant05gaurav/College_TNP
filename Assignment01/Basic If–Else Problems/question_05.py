# Write a program to check whether a person is eligible to vote (age >= 18).

def vote_eligibility (age):
    if(age >= 18):
        print("You are eligible to vote!!")
    else:
        print("You're not eligible for voting!!")
    
age = int(input("Enter your age to whether you are eligible to vote or not: "))

vote_eligibility(age)