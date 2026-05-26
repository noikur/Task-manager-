print("Task manager API")
tasks = []

def displayTasks(all_tasks):
    print  ('\nYour task: ')
    for index, task in enumerate(all_tasks):
        print(f'{index+1}: {task}')

def newOpe(all_tasks):
    operation = input("Press 'A' to add new task, 'E' to edit task, 'R' to remove taks, 'Q' to escape task: ")

    if operation == 'a':
        addTask(all_tasks)
    elif operation == 'e':
        updateTask(all_tasks)
    elif operation == 'q':
        return
    elif operation == 'r':
        deleteTask(all_tasks)
    else:
        print("invalid option")
# create
def addTask(all_tasks):
    new_task = input('add a task: ')
    all_tasks.append(new_task)

    displayTasks(all_tasks)
    newOpe(all_tasks)



# update
def updateTask(all_tasks):
    update_Task = input('enter task you want to update: ')
    new_task = input('new task: ')
    all_tasks[int(update_Task)-1] = new_task
    print(f'\nItem {update_Task} updated')

    displayTasks(all_tasks)
    newOpe(all_tasks)

# delete
def deleteTask(all_tasks):
    remove_task = input('Enter the number of task you want to remove: ')
    all_tasks.remove(remove_task[int(remove_task)-1])
    print(f'\nItem {remove_task} removed')

    displayTasks(all_tasks)
    newOpe(all_tasks)

addTask(tasks)