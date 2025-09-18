""" import re

# Dictionary to store user data
users = {}

def register():
    print("\n** Registration **")
    username = input("Enter a username: ")
    if username in users:
        print("Username already exists. Try a different one.")
        return
    
    email = input("Enter your email: ")
    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        print("Invalid email format. Please try again.")
        return
    
    password = input("Enter a password: ")
    confirm_password = input("Confirm your password: ")
    
    if password != confirm_password:
        print("Passwords do not match. Please try again.")
        return
    
    users[username] = {"email": email, "password": password}
    print("Registration successful! You can now log in.")

def login():
    print("\n** Login **")
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    
    if username in users and users[username]["password"] == password:
        print(f"Welcome back, {username}!")
    else:
        print("Invalid username or password. Please try again.")

def main():
    while True:
        print("\n** Feghas Registration Console **")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        
        choice = input("Enter your choice: ")
        
        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1, 2, or 3.")

if __name__ == "__main__":
    main()
 """