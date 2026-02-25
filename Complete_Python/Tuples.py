#Introduction to tuples in python
#Creating a tuple
my_tuple = (1, 2, 3, 4, 5)
print("Original Tuple:", my_tuple)  # Outputs: Original Tuple: (1, 2, 3, 4, 5)

#Accessing tuple elements
print("First element:", my_tuple[0])  # Outputs: First element: 1
print("Last element:", my_tuple[-1])  # Outputs: Last element: 5

#Slicing a tuple
print("Sliced Tuple (1:4):", my_tuple[1:4])  # Outputs: Sliced Tuple (1:4): (2, 3, 4)

#Tuples are immutable, so we cannot modify them directly
#However, we can create a new tuple by concatenating existing tuples
new_tuple = my_tuple + (6, 7)
print("New Tuple after concatenation:", new_tuple)  # Outputs: New Tuple after concatenation: (1, 2, 3, 4, 5, 6, 7)

#Finding the length of a tuple
print("Length of the tuple:", len(my_tuple))  # Outputs: Length of the tuple: 5

#Iterating through a tuple
print("Iterating through the tuple:")
for element in my_tuple:
    print(element)  # Outputs: 1, 2, 3, 4, 5

#Tuple unpacking
a, b, c, d, e = my_tuple
print("Unpacked values:", a, b, c, d, e)  # Outputs: Unpacked values: 1 2 3 4 5

#Nested tuples
nested_tuple = ((1, 2), (3, 4), (5, 6))
print("Nested Tuple:", nested_tuple)  # Outputs: Nested Tuple: ((1, 2), (3, 4), (5, 6))
print("First element of the first nested tuple:", nested_tuple[0][0])  # Outputs: First element of the first nested tuple: 1

