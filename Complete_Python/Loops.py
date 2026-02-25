#Introduction to loops in Python
#For loop
for i in range(5):
    print("For loop iteration:", i)  # Outputs: For loop iteration: 0, 1, 2, 3, 4

#While loop
count = 0
while count < 5:
    print("While loop count:", count)  # Outputs: While loop count: 0, 1, 2, 3, 4
    count += 1  

#Using break in a loop
for i in range(10):
    if i == 5:
        print("Breaking the loop at i =", i)  # Outputs: Breaking the loop at i = 5
        break
    print("Current value of i:", i)  # Outputs: Current value of i: 0, 1, 2, 3, 4

#Using continue in a loop
for i in range(10):
    if i % 2 == 0:
        continue  # Skip even numbers
    print("Current odd value of i:", i)  # Outputs: Current odd value of i: 1, 3, 5, 7, 9

#Using else with a loop
for i in range(5):  
    print("Loop iteration:", i)  # Outputs: Loop iteration: 0, 1, 2, 3, 4
else:
    print("Loop completed without break")  # Outputs: Loop completed without break

#Nested loops
for i in range(3):
    for j in range(2):
        print(f"Nested loop i: {i}, j: {j}")  # Outputs: Nested loop i: 0, j: 0; Nested loop i: 0, j: 1; etc.
        
#Using pass in a loop
for i in range(5):
    if i == 2:
        pass  # Placeholder for future code
    print("Current value of i:", i)  # Outputs: Current value of i: 0, 1, 2, 3, 4
