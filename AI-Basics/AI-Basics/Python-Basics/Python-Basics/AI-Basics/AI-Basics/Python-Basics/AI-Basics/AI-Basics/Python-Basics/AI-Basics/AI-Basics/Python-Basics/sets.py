# Python Sets

numbers = {10, 20, 30, 40, 50}

# Display set
print("Original Set:", numbers)

# Add an element
numbers.add(60)
print("After Adding:", numbers)

# Remove an element
numbers.remove(20)
print("After Removing:", numbers)

# Find set length
print("Total Elements:", len(numbers))

# Check an element
print("Is 30 Present?", 30 in numbers)

# Set operations
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print("Union:", set1.union(set2))
print("Intersection:", set1.intersection(set2))
