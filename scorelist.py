# Given list of test scores
scores = [65, 88, 42, 90, 73, 55]

# Initialize counters
above_70 = 0
below_or_equal_70 = 0

# Loop through each score
for score in scores:
    if score > 70:
        above_70 += 1
    else:
        below_or_equal_70 += 1

# Print results
print("Scores above 70:", above_70)
print("Scores 70 or below:", below_or_equal_70)
