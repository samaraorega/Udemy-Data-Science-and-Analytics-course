#Syntax and semantics of Python
#Syntax refers to the structure of the code.
#Semantics refers to the meaning behind the code.

#Basic syntax rules
#1. Case sensitivity

name = "Alice"
Name = "Bob"
print(name)  # Outputs: Alice
print(Name)  # Outputs: Bob

#2.  Indentation- Python uses indentation to define blocks of code.
def greet():
    print("Hello, World!")  # Correct indentation  

greet()

#3. Comments- Use # for single-line comments and triple quotes for multi-line comments.
# This is a single-line comment
"""
This is a multi-line comment
spanning multiple lines.
"""
print("Comments are important!")  # Outputs: Comments are important!

# Line continuation- Use backslash (\) to continue a line of code.
total = 1 + 2 + 3 + \
        4 + 5 + 6
print(total)  # Outputs: 21

#Multi-line statements- Enclose expressions in parentheses, brackets, or braces.
numbers = [1, 2, 3,
           4, 5, 6] 
print(numbers)  # Outputs: [1, 2, 3, 4, 5, 6]

#Multiple statements on a single line- Use a semicolon (;) to separate multiple statements.
a = 5; b = 10; c = a + b
print(c)  # Outputs: 15


#Whitespace- Avoid unnecessary whitespace in expressions.
x=10    
y = 20
z = x + y

print(z)  # Outputs: 30
#Naming conventions- Use meaningful names for variables and functions.
def calculate_area(radius): 
    pi = 3.14
    return pi * radius * radius
area = calculate_area(5)
print(area)  # Outputs: 78.5

#Reserved keywords- Avoid using Python's reserved keywords as variable or function names.
# Example of a reserved keyword: def, return, if, else, etc.
# Incorrect usage:
# def = 10  # This will raise a syntax error
# Correct usage:
def my_function():
    return "This is a valid function name."
print(my_function())  # Outputs: This is a valid function name.
