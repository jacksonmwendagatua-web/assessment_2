# Admission Fee Program

# Ask the user for their name and age
name = input("Enter your name: ")
age = int(input("Enter your age: "))

# Determine the fee based on age
if age < 12:
    fee = 100
elif 12 <= age <= 18:
    fee = 200
else:
    fee = 300

# Print the result
print(f"{name} pays {fee} KES for admission.")
