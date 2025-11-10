# Given dictionary
user_profile = {
    "name": "Jane Doe",
    "email": "jane@example.com",
    "verified": False
}

# Ask the user for verification input
answer = input("Has the user verified their account? (yes/no): ").lower()

# Check the answer and update accordingly
if answer == "yes":
    user_profile["verified"] = True
    print("Updated profile:", user_profile)
else:
    print("Verification pending.")
