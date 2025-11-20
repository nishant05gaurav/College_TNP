'''
Write a program to calculate electricity bill based on units:

Up to 100 units: ₹5 per unit,
101–200 units: ₹7 per unit,
Above 200 units: ₹10 per unit.
'''

def ElectricityBill (unit):
    if(unit <= 100):
        print("Your bill is: ", (5*unit))
    elif(unit > 100 and unit <= 200):
        print("Your electricity bill is:", (7*unit))
    else:
        print("Your electricity bill is:", (10*unit))

unit = int(input("Enter the total unit to generate your electricity bill: "))
ElectricityBill(unit)