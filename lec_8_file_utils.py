def write_text_w(filename, content):
    with open(filename, "w") as file: 
        file.write(content + "\n")
        
        
def write_text_a(filename, content):
    with open(filename, "a") as file: 
        file.write(content + "\n")


def read_text_r(filename):
    with open(filename, "r") as file: 
        return file.read()
        
######################  Split Notes App Into Modules ###########

def add_append_note(filename, note):
    with open(filename, "a") as file: 
        file.write(note + "\n")
        
def add_new_note(filename, note):
    with open(filename, "w") as file: 
        file.write(note + "\n")

def read_notes(filename): 
    try: 
        with open(filename, "r") as file: 
         return file.read()
    except FileNotFoundError:
        return "No notes found yet"

