#Introduction to lists in Python
#Creating a list
my_list = [1, 2, 3, 4, 5]
print("Original List:", my_list)  # Outputs: Original List: [1, 2, 3, 4, 5]

#Accessing list elements
print("First element:", my_list[0])  # Outputs: First element: 1
print("Last element:", my_list[-1])  # Outputs: Last element: 5

#Slicing a list
print("Sliced List (1:4):", my_list[1:4])  # Outputs: Sliced List (1:4): [2, 3, 4]

#Modifying a list
my_list[2] = 10
print("Modified List:", my_list)  # Outputs: Modified List: [1,2, 10, 4, 5]  

#Adding elements to a list
my_list.append(6)
print("List after appending 6:", my_list)  # Outputs: List after appending 6: [1,2, 10, 4, 5, 6]
my_list.insert(1, 7)
print("List after inserting 7 at index 1:", my_list)  # Outputs: List after inserting 7 at index 1: [1,7,2, 10, 4, 5, 6]

#Removing elements from a list
my_list.remove(10)
print("List after removing 10:", my_list)  # Outputs: List after removing 10: [1,7,2, 4, 5, 6]
popped_element = my_list.pop()
print("Popped element:", popped_element)  # Outputs: Popped element: 6
print("List after popping an element:", my_list)  # Outputs: List after popping an element: [1,7,2, 4, 5]

#Finding the length of a list
print("Length of the list:", len(my_list))  # Outputs: Length of the list: 5

#Iterating through a list
print("Iterating through the list:")
for element in my_list:
    print(element)  # Outputs: 1, 7, 2, 4, 5

#List comprehension
squared_list = [x ** 2 for x in my_list]
print("Squared List:", squared_list)  # Outputs: Squared List: [1, 49, 4, 16, 25]

#Nested lists
nested_list = [[1, 2], [3, 4], [5, 6]]
print("Nested List:", nested_list)  # Outputs: Nested List: [[1, 2], [3, 4], [5, 6]]
print("First element of the first nested list:", nested_list[0][0])  # Outputs: First element of the first nested list: 1

