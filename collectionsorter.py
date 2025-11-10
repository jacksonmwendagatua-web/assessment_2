import random

# Create a list of 7 random integers (range 1–20 for example)
numbers = [random.randint(1, 20) for _ in range(7)]

print("Generated numbers:", numbers)

# Counter for numbers greater than 10
count = 0

# Loop through the list
for num in numbers:
    if num <= 10:
        continue  # Skip numbers <= 10
    print(num)
    count += 1

# Print the total count
print("Total numbers greater than 10:", count)
