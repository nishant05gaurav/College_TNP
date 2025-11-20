# Write a program to classify BMI value: Underweight (<18.5), Normal (18.5-24.9), Overweight (25-29.9),Obese (30+).

def BMI(bmi):
    if bmi < 18.5:
        print("Underweight")
    elif bmi < 25:           
        print("Normal")
    elif bmi < 30:          
        print("Overweight")
    else:                 
        print("Obese")

bmi = float(input("Enter your BMI value: "))
BMI(bmi)