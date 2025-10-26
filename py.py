# Program to calculate the symmetric difference of two sets

# Get input from the user
set1 = set(input("Enter elements of the first set separated by spaces: ").split())
set2 = set(input("Enter elements of the second set separated by spaces: ").split())

# Calculate symmetric difference
sym_diff = set1.symmetric_difference(set2)
# Alternatively: sym_diff = set1 ^ set2

# Display results
print("\nFirst Set:", set1)
print("Second Set:", set2)
print("Symmetric Difference:", sym_diff)
