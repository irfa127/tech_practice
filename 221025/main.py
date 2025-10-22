
a=(1,2,3)
print(a[0])
# Activity 1: Tuples Basics
# Given the tuple: 
# Determine the length of the fruits tuple.
fruits = ("apple", "banana", "cherry", "mango", "banana")
print(len(fruits))

# Address the following:


# Identify the index of the initial occurrence of "banana".
fruits = ("apple", "banana", "cherry", "mango", "banana")
fruit=fruits.index("banana")
print(fruit)

# Attempt to modify "cherry" to "grape" within the tuple. Explain the outcome and the reason behind it.
# fruits = ("apple", "banana", "cherry", "mango", "banana")
# fruits[2]="grapes"
# print(fruits)

# TypeError: 'tuple' object does not support item assignment 
# because tuple is immutable 


# Transform the tuple into a list, make a modification, and then convert it back to a tuple.

a=(1,2,3)
b=list(a)
b.append("")
b[2]=4
a = tuple(b) 
print(b)



# Activity 2: Tuples Grouping
# Given the following tuples:
colors = ("red", "green", "blue")
shapes = ("circle", "square", "triangle")


# Perform the following operations:
# Combine colors and shapes to create a new tuple called art.
art = colors + shapes
print(art)
# Demonstrate how to repeat a tuple, specifically colors three times.
repeated_colors = colors * 3

print(repeated_colors)

# Add an art element called “Diamond” to the art tuple.

art = art + ("Diamond",)
print(art)
# Extract and print the middle element from the art tuple using slicing.
middle_index = len(art) // 2
middle_element = art[middle_index]
print( middle_element)
# Verify if the string "square" exists within the art tuple.
if "square" in art:
    print(True)
else:
    print(False)

#     Activity 3: Tuple Operations

# Given the following list of student marks:

marks = (78, 85, 69, 90, 85)

# Perform the following operations:
# Determine the highest and lowest marks.
highest = max(marks)
lowest = min(marks)

print("Highest mark:", highest)
print("Lowest mark:", lowest)
# Count the occurrences of the mark 85.
count = marks.count(85)

print("Number of times 85 :", count)
# Calculate the average marks using the sum() and len() functions.
average = sum(marks) / len(marks)

print("Average mark:", average)



# The monthly_rainfall tuple provides the rainfall in millimeters for each month from January to December:

rainfall = (120, 150, 120, 180, 120, 90, 110, 130, 100, 140, 120, 160)
total_rainfall = sum(rainfall)
print("Total annual rainfall:", total_rainfall, "mm")

# Determine the average rainfall for the year.
average_rainfall = sum(rainfall) / len(rainfall)

print("Average rainfall for the year:", average_rainfall, "mm")


# Identify the month(s) with exactly 120 mm of rainfall. (Hint: Consider using enumerate() or .count().) Print the count of months (Must have)
count_120 = rainfall.count(120)
print("Number of months with 120 mm rainfall:", count_120)
# Bonus: If Possible -> Print the names of the months which had 120 mm rainfall (HINT: use a dictionary variable and map it)
# Find the highest and lowest rainfall values recorded.
month_names = (
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
)

months_with_120 = []
for index, rain in enumerate(rainfall):
    if rain == 120:
        months_with_120.append(month_names[index])

print("Months with 120 mm rainfall:", months_with_120)



highest = max(rainfall)
lowest = min(rainfall)

# Find the highest and lowest rainfall values recorded.
print("Highest rainfall:", highest, "mm")
print("Lowest rainfall:", lowest, "mm")