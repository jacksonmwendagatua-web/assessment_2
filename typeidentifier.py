# Ask the user for any input
value = input("Enter any value: ")

# Try to determine the type
# Check if it's an integer
if value.isdigit():
    value = int(value)
elif value.replace('.', '', 1).isdigit() and value.count('.') < 2:
    value = float(value)
else:
    value = str(value)

# Print the raw input and its type
print("You entered:", value)
print("Data type:", type(value))
