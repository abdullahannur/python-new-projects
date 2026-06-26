# 9 - Final Project
# Lesson 8 Mini Project: Modular Notes App

import config as conf
import file_utils as utils

while True:
    print(conf.APP_NAME)
    print("1. Add note")
    print("2. View notes")
    print("3. Exit")

    choice = input("Choose: ")
    if choice == "1":
        note = input("Note: ")
        utils.add_note(conf.NOTES_FILE, note)

    elif choice == "2":
        print(f"Read all Content: {utils.read_notes(conf.NOTES_FILE)}")

    elif choice == "3":
        print("Goodbye")
        break
    else:
        print("Invalid choice")

print("Life")
