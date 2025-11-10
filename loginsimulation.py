# Set stored credentials
stored_email = "user@example.com"
stored_password = "12345"

# Ask the user for input
email = input("Enter your email: ")
password = input("Enter your password: ")

# Check credentials
if email == stored_email and password == stored_password:
    print("Login successful!")
else:
    print("Invalid credentials!")
