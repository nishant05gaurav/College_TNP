import os
import random
from datetime import datetime

def load_users():
    users = {}
    if os.path.exists("users.txt"):
        with open("users.txt", "r") as f:
            for line in f:
                data = line.strip().split("|")
                if len(data) == 6:
                    enroll, name, email, branch, year, password = data
                    users[enroll] = {
                        "name": name,
                        "email": email,
                        "branch": branch,
                        "year": year,
                        "password": password
                    }
    return users

def save_users(users):
    with open("users.txt", "w") as f:
        for enroll, d in users.items():
            f.write(f"{enroll}|{d['name']}|{d['email']}|{d['branch']}|{d['year']}|{d['password']}\n")

# Registration
def register():
    print("\n--- Registration ---")
    enroll = input("Enrollment No: ")

    users = load_users()
    if enroll in users:
        print("User already registered!\n")
        return

    name = input("Name: ")
    email = input("Email: ")
    branch = input("Branch: ")
    year = input("Year: ")
    password = input("Password: ")

    users[enroll] = {
        "name": name,
        "email": email,
        "branch": branch,
        "year": year,
        "password": password
    }

    save_users(users)
    print("Registration completed!\n")

# Login
def login():
    print("\n--- Login ---")
    enroll = input("Enrollment/Admin ID: ")
    password = input("Password: ")

    # Admin
    if enroll == "admin" and password == "admin123":
        return "admin"

    users = load_users()
    if enroll in users and users[enroll]["password"] == password:
        return enroll
    else:
        print("Invalid login\n")
        return None


# Questions:
def load_questions(file):
    questions = []
    
    if not os.path.exists(file):
        print("Question file missing!")
        return questions

    with open(file, "r") as f:
        for line in f:
            data = line.strip().split("|")
            if len(data) == 6:
                q, a, b, c, d, correct = data
                questions.append((q, a, b, c, d, correct))

    return questions

#  Quiz:
def quiz(enroll):
    print("\n--- Categories ---")
    print("1. DSA")
    print("2. DBMS")
    print("3. PYTHON")

    choice = input("Choose: ")

    if choice == "1":
        file = "questions_dsa.txt"
        category = "DSA"
    elif choice == "2":
        file = "questions_dbms.txt"
        category = "DBMS"
    elif choice == "3":
        file = "questions_python.txt"
        category = "PYTHON"
    else:
        print("Invalid")
        return

    questions = load_questions(file)
    if not questions:
        return

    random.shuffle(questions)
    questions = questions[:5]

    score = 0

    for i, q in enumerate(questions, 1):
        print(f"\nQ{i}. {q[0]}")
        print("A)", q[1])
        print("B)", q[2])
        print("C)", q[3])
        print("D)", q[4])

        ans = input("Your answer: ").upper()

        if ans == q[5]:
            score += 1

    print(f"\nYour Score: {score}/5")

    with open("scores.txt", "a") as f:
        f.write(f"{enroll}|{category}|{score}|5|{datetime.now()}\n")

# Profile
def view_profile(enroll):
    users = load_users()
    u = users.get(enroll)

    print("\n--- Profile ---")
    print("Enrollment:", enroll)
    print("Name:", u["name"])
    print("Email:", u["email"])
    print("Branch:", u["branch"])
    print("Year:", u["year"])

def update_profile(enroll):
    users = load_users()

    print("\n--- Update Profile ---")
    users[enroll]["name"] = input("New Name: ")
    users[enroll]["email"] = input("New Email: ")
    users[enroll]["branch"] = input("New Branch: ")
    users[enroll]["year"] = input("New Year: ")

    save_users(users)
    print("Profile updated!\n")

#  Menu:
def user_menu(enroll):
    while True:
        print("\n--- User Menu ---")
        print("1. Attempt Quiz")
        print("2. View Profile")
        print("3. Update Profile")
        print("4. Logout")

        c = input("Choose: ")

        if c == "1":
            quiz(enroll)
        elif c == "2":
            view_profile(enroll)
        elif c == "3":
            update_profile(enroll)
        elif c == "4":
            break
        else:
            print("Invalid!")

#  main() function:
def main():
    while True:
        print("\n=== Quiz Application ===")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            register()
        elif choice == "2":
            user = login()
            if user == "admin":
                print("\nAdmin Panel (View files manually)")
            elif user:
                user_menu(user)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")

main()
