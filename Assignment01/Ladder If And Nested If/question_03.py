'''
Write a program to assign grades based on marks:

90-100: A,
75-89: B,
50-74: C,
35-49: D,
<35: Fail.
'''

def AssignGrade(marks):
    if( marks > 90 and marks < 100):
        print("A")
    elif( marks > 75 and marks < 89):
        print("B")
    elif( marks > 50 and marks < 74):
        print("C")
    elif( marks > 35 and marks < 49):
        print("D")
    else:
        print("Fail")
    
    
marks = int(input("Enter your marks to check your grade: "))
AssignGrade(marks)