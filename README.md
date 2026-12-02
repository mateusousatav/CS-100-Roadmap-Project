# CS-100-Roadmap-Project

11-15-2026
Author: Mateus Viegas

Completed the following functions:
1. add_task()
2. remove_task()
3. display_tasks()
4. modify_task()
5. toggle_completion()

AI Usage and Other Resources:

While coming up with the best way to hangle the logic of the functions, I utilized Google and Google's AI Overview to give myself ideas. It was through Google's AI that I realized a 'try-except' based logical framework would be best for this type of project -- or at least it is to the best of my knowledge. I also used AI Overview to help me debug and fix some issues. I asked it to explain why my code wasn't running and asked for the best way to fix it without it just giving me the answer. Through Google AI I learned the basics of a 'try-except' block and error handling. I also got a good grasp on python's datetime module and how to handle dates.

11-23-2026
Author: Mateus Viegas

Worked on the main program loop.

AI Usage and Other Resources:

While writing the main while loop for the program, I kept getting rendering issues, for example, sometimes the loop would run an infinite amount of times. I attempted to debug it myself and when I couldnt find the issue, I used Google's AI to pinpoint the errors that resulted in the infinite loop. I asked it to show me where the errors lie instead of plainly giving me the answer.

12-2-2026
Author: Nate Falciola

Overview of program:

Our program allows the user to keep track of different tasks that they have, such as homework assignments, events, clubs, organizations, volunteer opportunities, family events, or even just basic miscellaneous tasks. This means the user can see what needs to be done and when it needs to be done, which allows them to prioritize their schedule and improve their time management and efficiency. Our program allows the user to enter tasks, task descriptions, and their due dates and automatically saves them to a .txt file. It also lets the user go back in and add, remove, or modify a task as well as mark a task as completed. Our program also lets the user view their list of tasks, which allows them to quickly understand what they need to prioritize. Our stretch goal was to make the task list and its details save in between sessions, so they would be there whenever the user closed and reopened the program. This means the program doesn't have to run constantly, which makes it more practical. The main features of the program are a function file, which houses all the functions we created, a main program, and a .txt file that the task list gets saved to. In order to run the program, simply run the main.py file. This will use the functions from the functions.py file and save tasks to the scheduleList.txt file. We tested the file handling in Google Collab and Visual Studio Code. We also tested the program in Github's terminal. Outside modules that we used include json, datetime, and pprint. We also imported functions from our functions.py file to our main file for use.

AI Usage:
None.







