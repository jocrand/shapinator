# functions to run the user menu and get the user's choice
import time   # for time.sleep() to control timing of display

def display_menu():
    time.sleep(1)
    print("\n\n*** SHAPINATOR MENU ***")
    print("1. Add a circle\n\
2. Add a rectangle\n\
3. See my collection\n\
4. Process a shapinator report\n\
5. Calculate areas\n\
6. End program\n")

def get_user_choice():
    choice = input("Please choose 1, 2, 3, 4, 5, or 6\n")
    return choice

def process_report():
    fname = input("Enter file name:\n")
    try:
        with open(fname) as f:
            lines = f.readlines()
        print("Here are the shapes in this collection report:\n")
        for line in lines:
            print(line, end='')
        
    except FileNotFoundError:
        print("Sorry, I couldn't find that report.")
        print("Try checking the file name.")