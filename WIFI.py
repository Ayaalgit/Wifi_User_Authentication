# WiFi User Authentication System

print("=== USERS REGISTRATION ===")

username = input("Create Username: ")
password = input("Create Password: ")

print("\nRegistration Successful!")

print("\n=== USER LOGIN ===")

login_username = input("Enter Username: ")
login_password = input("Enter Password: ")

if login_username == username and login_password == password:
    print(f"\nWelcome {username}!")
    print("WiFi Access Granted.")
else:
    print("\nInvalid Username or Password!")
    print("WiFi Access Denied.")
