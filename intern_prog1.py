#password strength checker

password=input("Enter the password:")

if len(password)<8:
    print("Paswword isn't strong enough")
else:
    print("Password is strong")

