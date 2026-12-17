import enum
import time


# Where all user tasks stored
task = []

# Shorter function to run some time delay
def rest(duration= 0.5):
    time.sleep(duration)

# Function that will show all the user task (i.e [1] Task 1)
def show_task(target=task):
    for index, data in enumerate(task, start=1):
            print(f"[{index}] {data}")
    rest()    
    
# Print the welcome text for the app
print("Welcome to a simple To - Do list app\nBy jeryc0")
rest()

while True:
    # Print the basic welcome menu and collecting the user input for the choosen menu.
    print("Main Menu: ")
    print("1. View Task\n2. Add Task\n3. Delete Task\n4. Exit")
    user_choice = input("Choose a menu by typing its index here: ")

    # All the logic according to the user input. (All the input will be in a string form)
    if user_choice == '1' and len(task) == 0:
        print("Please wait for a while we're currently viewing your tasks")
        rest()
        print("It looks like you didn't have any still! Try to add some task first!")
        rest()
    elif user_choice == '1' and len(task) >= 1:
        print("Please wait for a while we're currently viewing your tasks")
        rest()
        print("Your Task: ")
        show_task()
    elif user_choice == '2':
        new_task = input("Input the task that you wanna add in here: ")
        rest()
        print("Please wait for a while we're currently adding your new task!")
        rest()
        task.append(new_task)
        print("Your new task looks like this: ")
        show_task()
        print("Your task succesfully added!")
        rest()
    elif user_choice == '3' and len(task) == 0:
        print("Please wait for a while we're currently viewing your tasks")
        rest()
        print("It looks like you didn't have any still! Try to add some task first!")
        rest()
    elif user_choice == '3' and len(task) >= 1:
        print("Please wait for a while we're currently viewing your tasks")
        rest()
        print("Your Task: ")
        show_task()
        delete_choice = int(input("Type the index of the list that you wanna remove here: "))
        if 0 < delete_choice <= len(task):
            task.pop((delete_choice - 1))
            print(f"Task with the index {delete_choice} succesfully removed! Here's your new task looks like: ")
            show_task()
        else:
            print("No task correspond with that index, try again!")
            rest()
    elif user_choice == '4':
        print("Closing the apps in a few second!")
        rest()
        break
    else:
        print("The option that you choose doesn't exist, try again!")
        rest()