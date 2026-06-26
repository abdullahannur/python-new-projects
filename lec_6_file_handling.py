# # # Things to learn

# # """
# # . creating .txt files
# # .. writing to files
# # ....  reading from files
# # .... appending new data
# # .. reading line by line
# # .. saving lists
# # .. working with .json
# # .. Mini project: Notes App or task Savar

# """

# ## First Concept: Writing to a File

with open("notes.txt", "w") as file:
    file.write("Hello, this is my first saved note.")

## W -- writing / override / create one if not exist

with open("notes.txt", "r") as file:
    content = file.read()

# print(content)

new_note = input("write something to save- ")

with open("my_note.txt", "w") as files:
    files.write(new_note)

with open("my_note.txt", "r") as files:
    content = files.read()

# print(content)

# ### 2
# """
# Next concept: "a" mode, which means append.
# "w" replaces the old content.
# "a" adds new content to the end.
# """
notes = []
for i in range(3):
    note = input("Provide 3 notes: ")
    notes.append(note)

with open("my_note2.txt", "a") as file:
    for note in notes:
        file.write(note + "\n")

# ### Shorter

with open("my_notes3.txt", "a") as file:
    for i in range(3):
        note = input("write a note- ")
        file.write(note + "\n")

# ### Next challenge 3: Read File Line by Line

with open("my_note.txt", "r") as file:
    for line in file:
        print(line.strip())

with open("my_note2.txt", "r") as file:
    for line in file:
        print(line.strip())

with open("my_notes3.txt", "r") as file:
    for line in file:
        print(line.strip())

with open("my_note2.txt", "r") as file:
    for line in file:
        print(f"Note: {line.strip()}")


# # Next challenge 4: Save a List to a File

tasks = ["study python", "practice coding", "build project"]

with open("tasks.txt", "w") as file:
    for task in tasks:
        file.write(task + "\n")

with open("tasks.txt", "r") as file:
    content = file.read()
print(content)

# # Save User Tasks 5

with open("user_tasks.txt", "w") as file:
    for i in range(3):
        task = input("Tasks: ")
        file.write(task + "\n")
with open("user_tasks.txt", "r") as file:
    task_number = 1

    for line in file:
        print(f"Task {task_number}: {line.strip()}")
        task_number += 1

with open("user_tasks.txt", "r") as file:
    for number, line in enumerate(file, start=1):
        print(f"Task {number}: {line.strip()}")

# Next challenge 6: Mini Project - Simple Task Manager

"""
Build a small program that:
Asks the user to enter 3 tasks.
Saves them to tasks.txt.
Reads the tasks back.
Prints them numbered like:

"""
with open("tasks2.txt", "w") as file:
    for i in range(3):
        task = input("Enter A task: ")
        file.write(task + "\n")
with open("tasks2.txt", "r") as file:
    for number, line in enumerate(file, start=1):
        print(f"task {number}: {line.strip()}")

"""
Next: Lesson 6 Upgrade Challenge
Improve the task manager so the user can choose how many tasks they want to enter.

"""
with open("tasks3.txt", "w") as file:
    total_tasks = int(input("How many tasks? "))
    for i in range(total_tasks):
        task = input("write a task: ")
        file.write(task + "\n")

with open("tasks3.txt", "r") as file:
    for number, line in enumerate(file, start=1):
        print(f"Task {number}: {line.strip()}")


# Next challenge: Save Dictionary Data to a File
import json
student = {
    "name": "osama",
    "score": 67,
    "grade": "B"
}

with open("student.txt", "w") as file:
    file.write(f"Name: {student['name']} \n")
    file.write(f"Score: {student['score']} \n")
    file.write(f"Grade: {student['grade']} \n")

with open("student.txt" , "r") as file:
    content = file.read()
    print(content)


"""
Next challenge: Intro to JSON
Text files are okay, but Python has a better way to save dictionaries: JSON.
JSON keeps the structure.
"""


student2 = {
    "name": "osama",
    "age": 25,
    "score": 67,
    "grade": "B"
}

with open("student2.json", "w") as file:
    json.dump(student2, file)

with open("student2.json", "r") as file:
    loaded_student = json.load(file)

print(loaded_student)
print(loaded_student["name"])


# Next challenge: Save a List of Dictionaries as JSON

# This is a list

students3 = [
    {"name": "osama", "score": 67, "grade": "B"},
    {"name": "arif", "score": 85, "grade": "A"},
    {"name": "sadia", "score": 92, "grade": "A"}
]

with open("students4.json", "w") as file:
    json.dump(students3, file)

with open("students4.json", "r") as file:
    loaded_student = json.load(file)

for student in loaded_student:
    print(f"{student['name']} - {student['score']} - {student['grade']}")


# Lesson 6 Mini Project: File-Based Notes App

"""
Add note
View notes
Exit
"""

"""
If user chooses 1, ask for a note and append it to notes_app.txt
If user chooses 2, read all notes from notes_app.txt and print them line by line
If user chooses 3, print "Goodbye" and stop
If user chooses anything else, print "Invalid choice"
"""

while True:
    print("1. Add note")
    print("2. View notes")
    print("3. Exit")

    choice = input("choose: ")

    if choice == "1":
        with open("notes_app.txt", 'a') as file:
            note = input("Note: ")
            file.write(note + "\n")
    elif choice == "2":
        with open("notes_app.txt", "r") as file:
            notes = file.read()
            print(notes)
    elif choice == "3":
        print("Good Bye")
        break
    else:
        print("Invalid choice")
