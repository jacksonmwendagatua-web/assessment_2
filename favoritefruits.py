# Given lists
colors = ["red", "green", "yellow"]
fruits = ["apple", "banana", "pear"]

# Counter for combinations
count = 0

# Nested loop to print all color–fruit combinations
for color in colors:
    for fruit in fruits:
        print(f"{color} : {fruit}")
        count += 1

# Print total number of combinations
print("Total combinations:", count)
