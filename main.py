# 'Main.py' will serve as the primary file where all the mainstream code is written,
# 'functions.py' will serve to house all the functions to be used in 'main.py.'

# When using variables/functions from 'functions.py' on 'main.py,' you must write in this format:
# [the name of the file you're importing].[code you're importing]
# For example,
# functions.add_task()
# Note, this must be done when referencing variables from 'functions.py' as well, such as 'task_list.'

import functions

# If the user has a file named "scheduleList.txt", the program will use that as a starting point for the task list.
# otherwise, it makes an empty one

try:
        functions.getList()
except:
        functions.task_list = []

name = input("\nGood day! May I ask for your name?\nEnter your name: ")
print(f"\nHello, {name}, please choose one of the following options below to get started" 
        "\n(Type the corresponding number to make a choice).")

while True:
    try:
        print("\nMENU")
        menu = int(input(
            "Add a Task (1)"
            "\nDelete a Task(2)"
            "\nView Current Tasks(3)"
            "\nModify an Existing Task(4)"
            "\nToggle Completion(5)"
            "\nExit Program(6)"
            "\nYour input: "
            )) 
           
        if menu < 1 or menu > 6:
            raise ValueError("Invalid input; please enter a number between 1 and 6.")
        if menu == 6:
                print("\nHave a good day!")

                # before ending the program, the current task list is saved to scheduleList.txt
                
                functions.updateFile()
                break
    except ValueError as err:
        print(err)
    print()
    if menu == 1:
        functions.add_task()
    if menu == 2: 
        functions.remove_task()
    if menu == 3:
        functions.display_tasks()
    if menu == 4:
        functions.modify_task()
    if menu == 5:
        functions.toggle_completion()
