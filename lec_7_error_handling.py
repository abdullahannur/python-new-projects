# This lesson teaches you how to stop your programs from crashing when users make mistakes.

# try and except

# Error handling lets us catch that problem

# Challenge 1

try:
    age = int(input("Age: "))     # Risky code goes here
    print(age)
except ValueError:
    print("Please enter a valid age: ")   # What to do if something goes wrong

"""
Users may type:
letters instead of numbers
empty input
invalid file names
divide by zero
missing file paths
"""

# Challenge 2 :  Safe Division

try:
    a = float(input("First number: "))
    b = float(input("Second number: "))

    result = a / b
    print(result)

except ZeroDivisionError:
    print("can't devide with zero")

except ValueError:
    print("write in right format")

# Challenge 3 : Handle Missing File

try: 
    with open("unknown.txt", "r") as file: 
        print(f"{file.read()}")

except FileNotFoundError:
    print("File not found.")

#Challenge 4: 

"""
Next concept: else with try/except

Meaning:

try: attempt risky code
except: run if error happens
else: run if no error happens
"""

try:
    number = int(input("Give a number: "))
   # print(number) #we avoid taking answer from risky zone
except ValueError: 
    print("provide a valid number")
else : 
    print(f"Double is {number * 2}")
    
    
## Next concept 5 : finally 

try:
    number = int(input("guess a number"))
except ValueError:
    print("Invalid number")
else:
    print(f"Square is {number ** 2}")
    print(f"Square is {number * number}")
finally: 
    print("process finished")

## Next challenge: Safe List Access

fruits = [
    "Apple", "Banana", "Mango"
]

try: 
    index = int(input("Enter index: "))
    print(fruits[index])
except ValueError: 
    print("Please enter a valid number.")
except IndexError: 
    print("No fruit at that index")
else: 
    print("Success")
finally: 
    print("Program closed")    

## Next challenge: Safe Dictionary Access

student = {
    "name": "Arif",
    "score": 85,
    "grade": 78 
}

try: 
    while True:
        print("1. name")
        print("2. score")
        print("3. grade")
        
        key = input("choose a key: ")
        print(f"{key}, {student[key]}")
        break 
    
except KeyError:
    print("Wrong Key")
else: 
    print("Key found")
finally: 
    print("Done")  

""" 
student = {
    "name": "Arif",
    "score": 85,
    "grade": 78
}

try:
    key = input("Choose a key (name, score, grade): ")
    print(f"{key}: {student[key]}")
except KeyError:
    print("Wrong key")
else:
    print("Key found")
finally:
    print("Done")
"""


"""
student = {
    "name": "Arif",
    "score": 85,
    "grade": 78
}

choices = {
    "1": "name",
    "2": "score",
    "3": "grade"
}

try:
    print("1. name")
    print("2. score")
    print("3. grade")

    choice = input("Choose: ")
    key = choices[choice]

    print(f"{key}: {student[key]}")

except KeyError:
    print("Wrong key")
else:
    print("Key found")
finally:
    print("Done")
"""

#### Next challenge 8: Custom Error Handler Function

#creating a function 

def handle_error(error):
    print(f"Error type: {type(error).__name__}")
    print(f"Reason: {error}")
    
try: 
    a = float(input("First number: "))
    b = float(input("Second number: "))
    
    operation = a / b 
    print(operation)
    
except (ValueError, ZeroDivisionError) as error: 
    handle_error(error)
    

## Lesson 7 Mini Project: Safe Notes App
### Upgrade your file-based notes app from Lesson 6. 

"""
Projects: 
1. Menu 
    1. Add note 
    2. View notes
    3. Exit
2. If user chooses 1, ask for a note and append it to safe_notes.txt.
3. If user chooses 2, try to read safe_notes.txt
4. If the file does not exist, catch FileNotFoundError and print:
5. If user chooses 3, print "Goodbye" and stop
6. Any other choice prints "Invalid choice".

Bonus: create a handle_error(error) function and use it for file errors.


"""

def handle_error(error):
    print(f"Error type: {type(error).__name__}")
    print(f"Reason: {error}")

"""
Your whole while True is inside one try. That means if the user chooses View Notes before the file exists, the program catches the error and then exits the app. Better: put try/except only around the risky file read.

"""
"""
You used int(input(...)), so if the user types "abc", your app crashes with ValueError. Since menu choices are simple, use string choices: "1", "2", "3".

"""
try: 
    while True: 
        print("1. Add note")
        print("2. View notes")
        print("3. Exit")
                                
        choice = int(input("Choose 1 or 2, or 3: "))
        if choice == 1 :
            note = input("Write a note: ")
            with open("safe_notes.txt", "a") as file: 
                file.write(note + "\n")
                print(f"Note: {note} , append successfully")
        elif choice == 2 : 
            with open("safe_notes.txt", "r") as file: 
                content = file.read()
                print(f"You are reading from safe_notex.txt: {content}")
        elif choice == 3 :
            print("Good bye")
            break 
        else: 
            print("Invalid choice")
        
except FileNotFoundError as error: 
    handle_error(error)
    print("No notes found yet") 
   

"""
def handle_error(error):
    print(f"Error type: {type(error).__name__}")
    print(f"Reason: {error}")


while True:
    print("1. Add note")
    print("2. View notes")
    print("3. Exit")

    choice = input("Choose 1, 2, or 3: ")

    if choice == "1":
        note = input("Write a note: ")

        with open("safe_notes.txt", "a") as file:
            file.write(note + "\n")

        print(f"Note: {note}, appended successfully")

    elif choice == "2":
        try:
            with open("safe_notes.txt", "r") as file:
                content = file.read()
                print(f"You are reading from safe_notes.txt:\n{content}")

        except FileNotFoundError as error:
            handle_error(error)
            print("No notes found yet.")

    elif choice == "3":
        print("Goodbye")
        break

    else:
        print("Invalid choice")
"""
        
