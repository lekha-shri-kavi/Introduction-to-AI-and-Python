# Python Tuples

fruits = ("Apple", "Banana", "Mango", "Orange")

# Display tuple
print("Fruits:", fruits)

# Access elements
print("First Fruit:", fruits[0])
print("Last Fruit:", fruits[-1])

# Find tuple length
print("Total Fruits:", len(fruits))

# Count an element
print("Banana Count:", fruits.count("Banana"))

# Find index
print("Mango Index:", fruits.index("Mango"))

# Loop through tuple
print("All Fruits:")

for fruit in fruits:
    print(fruit)
