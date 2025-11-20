# Write a program to check whether a given character is a vowel or consonant.

def characterCheck (character):
    char = character.lower()
    if(len(character) != 1 or not char.isalpha()):
        print("Please enter a single character digit")
    elif( character == 'a' or character == 'e' or character == 'i' or character == 'o' or character == 'u'):
        print("It's vowel")
    else:
        print("It's constant")

character = str(input("Enter the character to check whether it's constant or vowel: "))

characterCheck(character)