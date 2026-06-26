# Lesson 8 : Modules and Project Structure

# 1
# from lec_8_operation import add, multiply
# let you use functions like, add()

# 2
import lec_8_file_utils as utils
import lec_8_config as config
import lec_8_validators as validate
import lec_8_operation as op
import lec_8_operation

# Lets you use module like lec_8_operation.add()
# function with dot notation

print(lec_8_operation.add(34, 45))

# 3
# Next challenge: Import With Alias
# Sometimes module names are long, so we give them a short name.
# nickname of imported module


print(op.multiply(45, 5))

# 4
# Next challenge: Create a Validator Module

try:
    age = input("whats your age? ")
    age = int(age)
except ValueError:
    print("provide valid age")
else:
    print("Done")

age_validate = validate.is_valid_age(age)
if age_validate:
    print("Valid Age")
    print(f"Your age is {age}")
else:
    print("Age in not valid")

"""
Polished ####### 

import lec_8_validators as validate

try:
    age = int(input("What's your age? "))
except ValueError:
    print("Provide valid age")
else:
    age_validate = validate.is_valid_age(age)

    if age_validate:
        print("Valid Age")
        print(f"Your age is {age}")
    else:
        print("Age is not valid")
"""

"""
Shorter #### 
import lec_8_validators as validate

try:
    age = int(input("What's your age? "))
except ValueError:
    print("Provide valid age")
else:
    if validate.is_valid_age(age):
        print("Valid Age")
        print(f"Your age is {age}")
    else:
        print("Age is not valid")
        
"""

while True:
    try:
        score = int(input("Whats your score? "))
    except ValueError as error:
        print(f"Provide a valid score: {error}")
    else:
        if validate.is_valid_score(score):
            print(f"Your valid score is: {score}")
            break
        else:
            print("Provide a valid score!")

"""
Codex: 

while True to keep asking until valid
try/except to catch non-number input
your validator module to check the score range
break to stop only when the score is valid
"""

"""
# Codex: 
# slightly polished 
while True:
    try:
        score = int(input("What's your score? "))
    except ValueError as error:
        print(f"Provide a valid score: {error}")
    else:
        if validate.is_valid_score(score):
            print(f"Your valid score is: {score}")
            break
        else:
            print("Score must be between 0 and 100.")
"""

# 5
# Next challenge: Create a File Utilities Module


utils.write_text_w("hello.txt", "First line")
utils.write_text_a("hello.txt", "Second line")

content = utils.read_text_r("hello.txt")
print(content)

# 6
# Next challenge: Split Notes App Into Modules

while True:
    print("1. Add note")
    print("2. View note")
    print("3. Exit")

    try:
        choice = int(input("choose a number: "))
    except ValueError:
        print("Invalid Input")
    else:
        if choice == 1:
            note = input("Note: ")
            utils.add_append_note("notes.txt", note)
        elif choice == 2:
            content = utils.read_notes("notes.txt")
            print(f"View your note: {content}")
        elif choice == 3:
            break
        else:
            print("Invalid Choice")

# 7
# Next challenge: Add Error Handling to File Utilities
# In lec_8_file_utils

# 8
# Next challenge: Create a Config Module


# Why this matters: if you ever want to change the file name, you change it in one place only: config.py.

note2 = ("this is a line using config from the main python page")
utils.add_append_note(config.NOTES_FILE, note2)

content = utils.read_notes(config.NOTES_FILE)
print(content)


