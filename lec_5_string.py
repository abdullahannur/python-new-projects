# Lesson 5: Strings and Text Processing

"""
In real programs, strings are everywhere:
names, emails, passwords, search text, file names, messages, usernames, API responses.

"""
# Common strings methods

text = " Python is easy "

print(text.upper())  # PYTHON IS EASY
print(text.lower())  # python is easy
print(text.title())  # Python Is Easy
print(text.strip())  # removes spaces at start/end

# Checking Text

email = "osama@example.edu"

print("@" in email)  # True
print(email.endswith('.edu'))
print(email.startswith('osama'))

# Replacing Text specific word

message = "I love Python"

new_message = message.replace("Python", "javacript")
print(new_message)

# Splitting text

full_name = "Osama Abdullah"

part_of_name = full_name.split()
print(part_of_name)

# Challenge 1
# firts ask for a name
# clean the text with strip
# print, lowercase, uppercase, titile case

your_name = input("Tell us your name: ").strip()

print(f"Uppercase: {your_name.upper()}")
print(f"Lowercase: {your_name.lower()}")
print(f"Title: {your_name.title()}")

# Challenge 2: Email Chcker

your_email = input("Provide your email address:").strip().lower()

if "@" in your_email and your_email.endswith(".com"):
    print("Valid Email")
else:
    print("Invalid Email")

# Challenge 3: Word Counter

sentence = input("Tell us something: ").strip()
words = sentence.split()

print(words)
print(f"Word count: {len(words)}")

# Challenge 4: Replace Word

sentence = input("tell a tale: ").lower()
replace_w = input("which word u wanna replace:").lower()
replace_with = input("to which word? ").lower()

new_sentence = sentence.replace(replace_w, replace_with)
print(new_sentence)

"""
sentence = input("Tell a tale: ").strip()
replace_w = input("Which word do you want to replace? ").strip()
replace_with = input("To which word? ").strip()

new_sentence = sentence.replace(replace_w, replace_with)

print(new_sentence)
"""

# Next challenge 5: Username Generator

full_name2 = input("Provide Full Name: ").lower()

user_name = full_name2.strip().replace(" ", "_")
print(f"Your UserName is: {user_name}")

"""
full_name = input("Provide Full Name: ")
username = full_name.strip().lower().replace(" ", "_")

print(f"Your username is: {username}")
"""

# Next challenge 6: Password Strength Checker

your_password = input("Write a password: ")
has_number = False
has_8_length = False

for character in your_password: 
    if character.isdigit():
        has_number = True 
        break               # reduce use of memory or something

# if len(your_password) >= 8: 
#     has_8_length = True 

# if has_8_length and has_number: 
#     print(f"Strong password")
# else: 
#     print("Weak password")

if len(your_password) >= 8 and has_number: 
    print("Strong Password")
else:
    print("Weak Password") 
    
    
# Next challenge 7: Search Word in Sentence

any_comment = input("tell a tale")
find_word = input("word u want from the tale? ")

if find_word.lower() in any_comment.lower():
    print('Found')
else:
    print("not found")
    
# Next challenge 8 : Clean Phone Number

your_phone = input("What's your phone number? ")

your_phone = your_phone.replace(" ", "")
your_phone = your_phone.replace("-", "")
your_phone = your_phone.replace("(", "")
your_phone = your_phone.replace(")", "")

print(your_phone) 

# Next Challenge 8 : Lesson 5 Mini Project: Text Analyzer


your_story = input("Tell a story: ")

your_story = your_story.strip()

words_in_story = your_story.split()
words_count = len(words_in_story)
words_count2 = len(your_story.split())
characters_in_story = len(your_story)

character_count = 0 
for character in your_story: 
    character_count += 1 

print(f"Lowercase v of story: {your_story.lower()}")
print(f"UpperCase v of story: {your_story.upper()}")
print(f"TitleCase v of Story: {your_story.title()}")

print(f"Total Word: {words_count}")
print(f"Total Word: {words_count2}")
print(f"Total Word: {len(your_story.split())}")

print(f"Total Character: {character_count}")
print(f"Total Character: {characters_in_story}")
print(f"Total Character: {len(your_story)}")

word_to_found = input("The word to found: ").strip()
if word_to_found.lower() in your_story.strip().lower():
    print('found')
else: 
    print("Not found")
    
word_to_replace = input("Replaceable word? ")
word_of_replace = input("change words to? ")

your_story = your_story.replace(word_to_replace, word_of_replace)

print(your_story)


"""
your_story = input("Tell a story: ").strip()

words_count = len(your_story.split())
characters_count = len(your_story)

print(f"Lowercase version: {your_story.lower()}")
print(f"Uppercase version: {your_story.upper()}")
print(f"Title case version: {your_story.title()}")

print(f"Total words: {words_count}")
print(f"Total characters: {characters_count}")

word_to_find = input("Word to find: ").strip()

if word_to_find.lower() in your_story.lower():
    print("Found")
else:
    print("Not found")

word_to_replace = input("Replaceable word? ").strip()
replacement_word = input("Change word to? ").strip()

updated_story = your_story.replace(word_to_replace, replacement_word)

print(updated_story)
"""

