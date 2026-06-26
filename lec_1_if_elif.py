score = int(input("whats your score"))

if 100 >= score and score >= 90 :
    print("A")
elif 89 >= score and score >= 80 :
    print("B")
elif 79 >= score and score >= 70 :
    print("C")
elif 69 >= score and score >= 60 :
    print("D")
elif 59 >= score and score >= 50 :
    print("E")
elif score <= 49 :
    print("F")
else:
    print("put a valid number")

 #### Login checker

correct_username = "admin"
correct_password = "1234"

username = input("type username:")
password = input("write password:")

if username == correct_username and password == correct_password:
    print("login successful")
else:
    print('wrong credentials')


 ### Personal Intro Generator

name = input("Write your name:")
age = input('How old are you?')
city = input("Which city are you from?")
p_language = input("Whats your favorite programming language:")

intro = f"""Hello, my name is {name}.\nI am {age} years old and I live in {city}. 
My favorite programming language is {p_language}.
My career goal is to become a backend developer.\nNext year, I will be {int(age) + 1}
"""
print(intro)

##  Coding a smart calculator 

first_number = int(input("1st No."))
second_number = int(input("2nd No."))
choose_operation = input("Choose- add , subtract, divide, multiply:").lower()

if choose_operation  == "add" : 
    print(f"Sum is {first_number + second_number}")
elif choose_operation == "subtract":
    print(f"Difference is {first_number - second_number}")
elif choose_operation == "multiply" :
    print(f"Product is {first_number * second_number}")
elif choose_operation == "divide":
    if second_number != 0: 
        print(f"{first_number/second_number}")
    else:
        print(f"second number can't be zero for division")
else:
    print("Invalid operation")
    
    
    
###### GRADE + Age Checker 

age_cal = float(input("How old are you?"))
score_cal = float(input("What's your score?"))

if 0 <= age_cal <= 12: 
    print("child")
elif 13 <= age_cal <= 17:
    print("teenager")
elif age_cal >= 18 : 
    print('adult')
elif age_cal < 0 : 
    print("invalid age")

if score_cal < 0 or score_cal > 100: 
    print('Invalid score')
elif 90 <= score_cal : 
    print('Grade A')
elif 80 <= score_cal : 
    print('Grade B')
elif 70 <= score_cal : 
    print('Grade C')
elif 60<= score_cal : 
    print('Grade D')
elif score_cal < 60: 
    print('Grade F')

