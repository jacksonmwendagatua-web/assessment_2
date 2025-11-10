# Given dictionary
myFamily = {
    "father": {"name": "John", "year": 1985},
    "mother": {"name": "Jane", "year": 1990}
}

# Ask the user for input
member = input("Enter 'father' or 'mother': ").lower()

# Check and print details
if member in myFamily:
    print("Name:", myFamily[member]["name"])
    print("Birth Year:", myFamily[member]["year"])
else:
    print("Family member not found.")
