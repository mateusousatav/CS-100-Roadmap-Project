# Functions

import json
from datetime import datetime
from pprint import pprint

task_list = []

# Makes task_list into a list version of the scheduleList file
# This makes it easier to work with

def getList():
    with open("scheduleList.txt", "r") as myFile:
        myList = myFile.readlines()
        for i in range(len(myList)):
            myList[i] = json.loads(myList[i])

    # task_list is set equal to something. Without "global", the program would declare a new list named "task_list".
    # In that case, the original task_list would remain unchanged
    global task_list
    task_list = myList


# Turns the scheduleList file into a copy of myList. Each line contains one task/dictionary
# If there isn't a file with that name, one is created

def updateFile():
    myList = task_list
    with open("scheduleList.txt", "w") as myFile:
        for i, line in enumerate(myList):
            json.dump(line, myFile)
            if i < len(myList) - 1:
                myFile.write("\n")


def add_task():

    # Prompts the user continuously for a description. 
    # The 'try/except' code checks whether the length of the description variable is 0, or if it is empty,
    # if so, the code raises a value error, which then immediately jumps to the 'except' block outputting the error.
    # This cycle continues until the user's input is deemed valid by the checker.

    while True:
        try:
            task_desc = input("Please write a description/name for your task: ")
            
            if len(task_desc) == 0 or task_desc.isspace():
                raise ValueError("The description you entered is invalid, please try again.")
            break
        except ValueError as error:
            print(error)

    # Like the code above, the code below checks the format of the 'due_date' variable.
    # The code attempts to convert 'due_date' into a datetime object in the format specified.
    # The neat thing about this datetime conversion is that Python will automatically check for the format specified
    # and throw a value error if 'due_date' is not the correct format.
    
    while True:            
        try:
            due_date = input("When is your task due? (MM/DD/YYYY): ")
            correct_date = datetime.strptime(due_date, "%m/%d/%Y")
            
            break
        except ValueError:
            print("The format you entered is invalid, please use (MM/DD/YYYY)")            

    completion_status = False

    if len(task_list) == 0:
        last_id = 1
    else:
        last_id = task_list[-1].get("id") + 1

    keys = ["task_desc", "due_date", "completion_status", "id"]
    values = [task_desc.strip(), due_date, completion_status, last_id]
    task = {}

    for i in range(len(keys)):
        task[keys[i]] = values[i]

    task_list.append(task)
    print("Successfully updated task list!\n")
    updateFile()

# If the task list is empty, a message is printed
# otherwise, the program iterates through the task list
# it iterates through each of these tasks, and prints all values stored within 

def display_tasks():
    if(len(task_list)) == 0:
        print("You currently have no tasks; please make another choice.")
    else:
        print("Here are your current tasks:\n")
        for task in task_list:
            for key in task:
                print(f"{key}: {task[key]}")

# If the task list is empty, a message is printed
# otherwise, the program asks for a valid id number
# The program checks for confirmation, deleting or not deleting the task depending on user input

def remove_task():
    if len(task_list) == 0:
        print("You have no tasks to remove; please make another choice.")
    else:
        remove = False
        while True:
            try:
                task_id = int(input("Which task would you like to remove? Type the ID number corresponding to your desired task.\nIf you don't want to remove a task anymore, type \'0\'\nYour input: "))
                if task_id == 0:
                    break
                elif task_id < 0 or task_id > len(task_list):
                    raise ValueError("Your input doesn't correspond to a task, please try again.")

                check = int(input(f"\nYou have selected task {task_id}, are you sure you want to remove this task?\nType \'1\' if YES\nType \'2\' if NO\nIf you don't want to remove a task anymore, type \'0\'\nYour input: "))
                if check == 0:
                    break
                elif check == 1:
                    remove = True
                    break
                elif check == 2:
                    raise ValueError("\nPlease choose another task to remove.")
                else:
                    raise ValueError("Your input doesn't correspond to any valid option. Please try again")
            except ValueError as err:
                print(err)
    
        if not remove:
            print("\nDeletion canceled.\n")
            return
        else:
            del task_list[task_id-1]
            print("Task removed.")

        # If a task is removed, the id's of each task are re-done to match their new positions in the list

        count = 1
        for task in task_list:
            task["id"] = count
            count += 1
        updateFile()

# If the task list is empty, a message is printed
# otherwise, the program asks for a valid id number
# The program then asks the user what they want to change
# depending on input, the program changes the description, the date, or nothing

def modify_task():
    if len(task_list) == 0:
        print("You have no tasks to modify; please make another choice.")
    else:
        is_desc = False
        is_date = False
        
        while True:
            try:
                task_id = int(input("Which task would you like to modify? Type the ID number corresponding to your desired task.\nIf you don't want to modify a task anymore, type \'0\'\nYour input: "))
                if task_id == 0:
                    break
                elif task_id < 0 or task_id > len(task_list):
                    raise ValueError("Your input doesn't correspond to a task, please try again.")
        
                mod = int(input("\nWhat about this task do you wish to modify?\nType \'1\' to change DESCRIPTION\nType \'2\' to change DUE DATE\nIf you don't want to modify a task anymore, type \'0\'\nYour input: "))
                if mod == 0:
                    break
                elif mod == 1:
                    desc = input("Enter another description/name for your task: ")
                    is_desc = True
                    break
                elif mod == 2:
                    while True:            
                        try:
                            due_date = input("Enter another due date for your task (MM/DD/YYYY): ")
                            correct_date = datetime.strptime(due_date, "%m/%d/%Y")
                            break
                        except ValueError:
                            print("The format you entered is invalid, please use (MM/DD/YYYY)")
                    is_date = True
                    break
                else:
                    raise ValueError("Your input doesn't correspond to any valid option. Please try again")
            except ValueError as err:
                print(err)

        if task_id == 0:
                print("Modification canceled.")
                return

        if is_desc:
                task_list[task_id - 1]["task_desc"] = desc
                print(f"Task {task_id}: Description modified successfully!")
                updateFile()
                return

        if is_date:
            task_list[task_id - 1]["due_date"] = due_date
            print(f"Task {task_id}: Due date modified successfully!")
            updateFile()
            return

# If the task list is empty, a message is printed
# otherwise, the program asks for a valid id number
# The program asks for confirmation, allowing the user to cancel the toggle or switch which task they're toggling

def toggle_completion():
    if len(task_list) == 0:
        print("You have no tasks to toggle; please make another choice.")
    else:
        complete = False
        while True:
                try:
                    task_id = int(input("Which task would you like to toggle the completion of? Type the ID number corresponding to your desired task.\nIf you don't want to modify a task anymore, type \'0\'\nYour input: "))
                    if task_id == 0:
                        break
                    elif task_id < 0 or task_id > len(task_list):
                        raise ValueError("Your input doesn't correspond to a task, please try again.")
                    
                    mod = int(input(f"\nAre you sure you want to toggle the completion of task {task_id}?\nType \'1\' if YES\nType \'2\' if NO\nIf you don't want to toggle the completion of this task anymore type \'0\'\nYour input: "))
                    if mod == 0:
                        break
                    elif mod == 1:
                        complete = True
                        break
                    elif mod == 2:
                        raise ValueError("\nPlease choose another task whose completion you'd like to toggle.")
                    else:
                        raise ValueError("Your input doesn't correspond to any valid option. Please try again")
                except ValueError as err:
                    print(err)
        if not complete:
            print("Completion toggle canceled successfully.")
            return
        else:
            # This part works because the completion status is a boolean variable
            # not True = False
            # not False = True
            
            task_list[task_id-1]["completion_status"] = not task_list[task_id-1]["completion_status"]
            updateFile()
            return
