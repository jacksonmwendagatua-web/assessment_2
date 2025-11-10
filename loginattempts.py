# Set the correct password
correct_password = "pass123"

# Initialize attempt counter
attempts = 0
max_attempts = 3

# While loop for login attempts
while attempts < max_attempts:
    password = input("Enter your password: ")
    
    if password == correct_password:
        print("Access granted")
        break
    else:
        print("Wrong password, try again")
        attempts += 1

# If all attempts used and access not granted
if attempts == max_attempts:
    print("Account locked.")
