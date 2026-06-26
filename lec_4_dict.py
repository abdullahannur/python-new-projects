# Task 1 : Creating a dictionary

person = {
    "name": "Arif",
    "age": 45,
    "city": "Dhaka",
    "favorite_language": "Bangla"

}

print(f"Name: {person['name']}")
print(f"Age: {person['age']}")
print(f"City: {person['city']}")
print(f"Favorite Language: {person['favorite_language']}")


# Task 2: changing and adding dictionary values.


"""
Use your person dictionary and do these 3 things:
Change "age" to a new number
Change "favorite_language" to "Python"
Add a new key called "career_goal"
Then print the full dictionary.

"""

person["age"] = 56
person["favorite_language"] = "Python"
person["career_goal"] = "Python Developer"

print(person)
print(person["career_goal"])

# Task 3 : looping through a dictionary.

for key, value in person.items():
    print(f"{key}: {value}")


# ### Next concept: list of dictionaries.

# Create a list called students.
# Inside it, add 3 dictionaries. Each dictionary should have:
# "name"
# "score"
# Then loop through the list and print

# Task 4

students = [
    {"name": "Osama", "score": 56},
    {"name": "Ashik", "score": 67},
    {"name": "Zakaria", "score": 76},
    {"name": "Toha", "score": 76},
    {"name": "Khalid", "score": 56},
]

for student in students:
    print(f"{student['name']} - {student['score']}")


# Task 5: Next challenge: Calculate Average From List of Dictionaries
scores = []
for student in students:
    scores.append(student["score"])

total = sum(scores)
print(f"average: {total/len(scores)}")

# Another method

total = 0
for student in students:
    total += student["score"]
average = total / len(students)
print(f"Avarage: {total / len(students)}")

# Next challenge 6 : Pass/Fail From List of Dictionaries

# create two empty lists

passed_students = []
failed_students = []

for student in students:
    if student["score"] >= 40:
        passed_students.append(student["name"])
    else:
        failed_students.append(student["name"])

print(f"Passed: {passed_students}")

# Next concept 7: nested dictionaries.

# A nested dictionary means a dictionary inside another dictionary.

new_student = {
    "Osama": {
        "grade": "A",
        "score": 85
    },
    "Abdullah": {
        "grade": "A-",
        "score": 73
    },
    "An Nur": {
        "grade": "B",
        "score": 65
    }
}

for name, info in new_student.items():
    print(f"{name} : {info['grade']} - {info['score']}")


# Student Records Manager With Dictionaries

"""
Build a program using a list of dictionaries.
Requirements:
 1. Create an empty list:
 2. Ask for 3 students
 3. For each student, ask:
name
score
4. Calculate grade using this rule:90+: A
80-89: B
70-79: C
60-69: D
below 60: F

Store each student like this:
5. Append each dictionary to students.

6. Print every student like:
Print:average score
highest score
lowest score
passed students, score >= 40
failed students, score < 40
"""

students2 = []


def grade_calculator(score):
    if score > 100 or score < 0:
        return "Invalid score"
    elif score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


for i in range(3):
    name = input("Tell a name: ")
    score = int(input("What's the score? "))
    grade = grade_calculator(score)

    student = {
        "name": name,
        "score": score,
        "grade": grade
    }

    students2.append(student)

for student in students2:
    print(f"{student['name']} - {student['score']} - {student['grade']}")


def calculate_average(scores):
    if len(scores) == 0:
        return "Nothing here"
    return sum(scores) / len(scores)


def get_highest(scores):
    return max(scores)


def get_lowest(scores):
    return min(scores)

def get_passed_students(students):
    passed_students = []

    for student in students:
        if student["score"] >= 40:
            passed_students.append(student["name"])

    return passed_students


def get_failed_students(students):
    failed_students = []

    for student in students:
        if student["score"] < 40:
            failed_students.append(student["name"])

    return failed_students

all_scores = []

for student in students2: 
    all_scores.append(student['score'])

print(f"Average score: {calculate_average(all_scores)}")
print(f"Highest score: {get_highest(all_scores)}")
print(f"Lowest score: {get_lowest(all_scores)}")

print(f"Passed student: {get_passed_students(students2)}")
print(f"failed student: {get_failed_students(students2)}")
    
