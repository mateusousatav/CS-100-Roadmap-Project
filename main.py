import json
from datetime import datetime

task_list = []

# functions

def add_task():
    task_desc = input("Please write a description/name for your task: ")

        # check whether task_desc is empty, or contains only spaces    
    while len(task_desc) == 0 or task_desc.isspace():
        task_desc = input("You didn't input a task; please write a description/name for your task: ")
                
    due_date = input("When is your task due? (MM/DD/YYYY): ")

    while True:
        while len(due_date) != 10:
            due_date = input("Your input may have been too little or too large; please try again in this format (MM/DD/YYYY): ")
        while "/" not in due_date:
            

    completion_status = False

    keys = ["task_desc", "due_date", "completion_status"]
    values = [task_desc.strip(), due_date, completion_status]
    task = {}

    for i in range(len(keys)):
        task[keys[i]] = [values[i]]

    task_list.append(task)
    print("Successfully updated task list!")

add_task()
print(task_list)

"""
while True:
    input = int(input("Would you like to add a task? (Type 1 for yes and 2 for no)"))
    while input != 1 or input != 2:
        input = int(input("Invalid input; try again. Would you like to add a task? (Type 1 for yes and 2 for no)"))
    if input == 1:
        add_task()
"""