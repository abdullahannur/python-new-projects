def add_note(filename, note): 
    with open(filename, "a") as file: 
        file.write(note + "\n")
    
    
def read_notes(filename): 
    try: 
        with open(filename, "r") as file: 
         return file.read()
    except FileNotFoundError:
        return "No notes found yet"