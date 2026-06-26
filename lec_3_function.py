# Task 1

def welcome_user(name):
    return "Welcome, {name}!"


welcome_user("Arif")

# Task 2 : Function With Return


def multiply(a, b):
    return a * b


result = multiply(4, 5)
print(result)

# Task 3: Reusable Calculator Functions


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"

    return a/b


print(add(4, 6))
print(multiply(38, 79))
print(subtract(4, 6))
print(divide(10, 5))
print(divide(10, 0))

# Task 4: Function That Works With Lists


def calculate_average(numbers):
    if len(numbers) == 0:
        return "No numbers provided"

    total = sum(numbers)
    length = len(numbers)
    return total / length


scores = [50, 50, 60, 50]
print(calculate_average(scores))

# Task 5: Grade Function


def get_grade(score):
    if score > 100 or score < 0:
        return "provide valid score"
    elif 100 >= score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


print(get_grade(56))

### Task 6: Pass/Fail Function

def is_passed(score):
    if score > 100 or score < 0:
        return "Not a valid number"
    elif score >= 40: 
        return True 
    else: 
        return False

print(is_passed(80))
print(is_passed(30))
print(is_passed(105))

### Shorter Version


def is_passed2(score):
    if score > 100 or score < 0:
        return "Invalid score"
    return score >= 40

### Task 7: List Filter Function

def get_even_numbers(numbers):
    if len(numbers) == 0:
        return "Nothing here"

    even_numbers = []

    for number in numbers:
        if number % 2 == 0:
            even_numbers.append(number)

    return even_numbers


print(get_even_numbers([2, 4, 5, 8, 10]))



### Mini Project: Function-Based Student Manager

def calculate_average(scores):
    if len(scores) == 0: 
        return "Nothing here"
    return sum(scores) / len(scores)

def get_highest(scores):
    return max(scores)

def get_lowest(scores):
    return min(scores)

def get_passed_students(students, scores):
    class enrolled_student:
        def __init__(self, name, data):
            self.username = name
            self.level = data 
    
    for score in scores: 
        if score >= 40: 
            position = scores.index(score)
            enrolled_student(students[position], score)

    return enrolled_student

def get_passed_students(students, scores):
    passed_student = []
    
    for i in range(len(scores)):
        if scores[i] >= 40: 
            passed_student.append(students[i])
    return passed_student
 
def get_failed_students(students, scores):
    faild_student = []
    for i in range(len(scores)):
        if scores[i] < 40: 
            faild_student.append(students[i])
    return faild_student

def get_failed_students(students, scores):
    
    class failed_student:
        def __init__(self, name, data):
            self.username = name
            self.level = data 
    
    for score in scores: 
        if score < 40: 
            position = scores.index(score)
            failed_student(students[position], score)

    print(failed_student)

student_names = []
student_scores = []

for i in range(5):
    info = input("Tell us a name:")
    info_score = int(input("whats his/her score:"))
    
    student_names.append(info)
    student_scores.append(info_score)
    
    print(f"info {i} update done")
    
for i in range(len(student_scores)):
    print(f"Student:{student_names[i]}, Score: {student_scores[i]}")
    
print(f"Average is: {calculate_average(student_scores)}")
print(f"Highest scores is {get_highest(student_scores)}")
print(f"Lowest score is {get_lowest(student_scores)}")


print(f"Passed: {get_passed_students(student_names, student_scores)}")
print(f"Failed: {get_failed_students(student_names, student_scores)}")    
    