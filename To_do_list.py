task = []

def menu():
    print ("To do list menu: ")
    print ("1) Add a task ")
    print ("2) View the tasks ")
    print ("3) Mark the task ")
    print ("4) Exit ")


def Add_task():
    Task = input("Enter your task: ")
    task.append({"task":Task , "Completed":False})
    print ("Task add successfully")

def View_task():
    print ("your to do list: ")
    if not task:
        print ("The list empty")
    else:
        for index , t in enumerate(task,1):
            status = "Completed" if t["Completed"] else "Not Completed"
            print(f"{index} . {t['task']} - {status}")

def Mark_task():
    View_task()
    try:
        task_index = int(input("Enter the task to mark as Completed ")) -1
        if 0 <= task_index < len(task):
            task[task_index]["Completed"]=True
            print("Task marked as Completed")
        else:
            print("Invalid task number , please try again")
    except ValueError:
        print("Invalid input")
def main():
    while True:
        menu()
        choice = input("Enter your chioce ")
        if choice == "1":
            Add_task()
        elif choice == "2":
            View_task()
        elif choice == "3": 
            Mark_task()
        elif choice == "4": 
              print (" Exiting the to do list")
              break
        else:
            print ("Invalid choice")

if __name__ == "__main__":
    main()