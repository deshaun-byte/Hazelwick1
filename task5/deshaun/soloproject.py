password = input("enter your password")
if len(password) >= 8 and any(char.isupper() for char in password) and any(char.isdigit() for char in password):
    print("strong")
elif len(password) == 6 and any(char.isupper() for char in password) and any(char.isdigit() for char in password):
    print("medium to weak")
else:
    print("make sure your password is at least 6 characters long and contains at least one uppercase letter and one digit.")