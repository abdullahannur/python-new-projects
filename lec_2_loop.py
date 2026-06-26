# LOOPS and LISTS
# A list stores multiple values

fruits = ["apple", "banana", "mango"]

print(fruits[0])
print(fruits[-1])
print(fruits[1])

# A loop repeats code:

for fruit in fruits:
    print(fruit)

# Create a list of 5 favorite foods, then use a for loop to print each food.

foods = ["biriyani", "mutton curry", "beef curry", "porota", "somusa"]

for food in foods:
    print(food)

# Next concept: adding items to a list.

"""
Your next challenge:
Create an empty list called movies
Ask the user for 3 favorite movies
Add each movie to the list using append()
Print the full list
Use a for loop to print each movie nicely

"""

movies = []
fan_favorite1 = str(input("Name 3 movies, No.1:"))
fan_favorite2 = str(input("Name 3 movies, No.2:"))
fan_favorite3 = str(input("Name 3 movies, No.3:"))

movies.append(fan_favorite1)
movies.append(fan_favorite2)
movies.append(fan_favorite3)

print(movies)

for movie in movies:
    print(movie)

"""
Next challenge:
Create an empty list called names.
Use a for loop with range(5) to ask for 5 names.

Then print
"""

names = []
for i in range(5):
    name = input("Tell a name:")
    names.append(name)
print(names)

for index, name in enumerate(names, start=1):
    print(f"{index} {name}")

"""
Next challenge: Total Calculator
Ask the user for 5 numbers using a loop. Store them in a list called numbers.
Then print:
the full list
the total sum
"""

numbers = []
for x in range(5):
    number = float(input('pick a number to get sum:'))
    numbers.append(number)

print(numbers)

sum = 0

for num in numbers:
    sum += num

print(sum)

total = sum(numbers)
print(total)


####

"""
Next challenge: Average Calculator
Ask the user for 5 numbers.
Then print:
the list
the total
the average

"""

# numbers = []

for x in range(5):
    number = float(input("Pick a random number: "))
    numbers.append(number)

total = sum(numbers)
average = total / len(numbers)

print(f"Numbers: {numbers}")
print(f"Total: {total}")
print(f"Average: {average}")

# ## Next concept: finding biggest and smallest values.

"""
Next challenge:
Ask the user for 5 numbers.
Then print:
the list
the total
the average
the biggest number
the smallest number

"""

numbers = []

for x in range(5):
    number = float(input("Pick random number: "))
    numbers.append(number)

total = sum(numbers)
quantity = len(numbers)
average = total / quantity
max_value = max(numbers)
min_value = min(numbers)

print(f"Numbers: {numbers}")
print(f"Total is {total}")
print(f"The average is {average}")
print(f"Maximum value is {max_value}")
print(f"Minimum value is {min_value}")

"""
Next challenge:
Ask the user for 5 whole numbers using int().

Loop through the numbers.
If a number is even, add it to even_numbers.
Otherwise, add it to odd_numbers.
Finally print:
all numbers
even numbers
odd numbers
"""

numbers = []
odd_numbers= []
even_numbers = []

for x in range(5):
    number = int(input("pick any number:"))
    numbers.append(number)
for y in numbers:
    if y % 2 == 0:
            even_numbers.append(y)      
    else:
            odd_numbers.append(y)

print(f"All numbers: {numbers}") 
print(f"Odd numbers: {odd_numbers}")
print(f"Even numbers: {even_numbers}")   
        
        
"""
Next challenge: Search in a List

"""
names = ["arif", "sadia", "karim", "nusrat", "rahim"]

searched_name = input('Search for a name:').lower()

if searched_name in names:
    print('Name found')
else:
    print('Name not found')
    
"""
Next challenge: Simple Shopping Cart
"""
items = []
prices = []

for x in range(3):
    item = input("What's the item?")
    price = int(input("what's the price?"))
    items.append(item)
    prices.append(price)

total_price = sum(prices)

print(f"All items: {items}")
print(f"All price {prices}")
print(f"Total price is {total_price}")

for i in range(len(items)):
    print(f"{items[i]} - {prices[i]}")

"""
Mini projects: Student Score Manager

1. Creates two empty lists.
2. Asks for 5 student names and their scores.
3. Prints each student with their score.
4. Prints.
    Average score: ...
    Highest score: ...
    Lowest score: ... 
5. Creates two new lists.

If a students score is 40 or above, add their name to passed_students.
Otherwise, add their name to failed_students

6 Print both lists.

This project combines lists, loops, indexes, sum(), len(), max(), min(), and conditionals.
"""

students = []
scores = []

for i in range(5):
    student = input("Student name:").lower()
    score = float(input("Student's score:"))
    if 0 > score or score > 100  :
        delete_last_input = scores.pop(-1)  ## Bug here, illogical
        valid_score = float(input('Add a valid score')) # need to be fixed
        scores.append(valid_score)
    else:
        students.append(student)
        scores.append(score)

for i in range(len(students)):
    print(f"{students[i]}-{scores[i]}")

total_score_all = sum(scores)
students_number = len(scores)

average_score = total_score_all / students_number 
highest_score = max(scores)
lowest_score = min(scores) 

print(F"Average score: {average_score} ")
print(F"Highest score: {highest_score}")
print(F"Lowest score: {lowest_score} ")

passed_students = []
failed_students = []

for i in range(len(scores)):
    if scores[i] >= 40: 
            passed_students.append(students[i])
    else:
            failed_students.append(students[i])
            
print(f"Passed Students: {passed_students}")
print(f"Failed Students: {failed_students}")