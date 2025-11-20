# Write a program to check whether a student has passed or failed (passing marks = 40).

def PassFail(marks):
    if(marks >= 40):
        print("You  passed")
    else:
        print("You fail")
        
marks = int(input("Enter the marks: "))

PassFail(marks)