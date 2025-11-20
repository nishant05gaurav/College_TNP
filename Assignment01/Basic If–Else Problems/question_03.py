#  Write a program to check if a given year is a leap year or not.

def leap_year(leap):
    if((leap % 4 == 0) and (leap % 100 != 0 or leap % 400 == 0)):
        print(f"Given year {leap} is a leap year")
    else:
        print(f"Given year {leap} is not a leap year")
        
leap = int(input("Enter a year to check if a given year is a leap year or not: "))

leap_year(leap)