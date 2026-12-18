tasks = [
    {"id": 1, "title": "Learn Python dicts", "done": True},
    {"id": 2, "title": "Build FastAPI routes", "done": False},
    {"id": 3, "title": "Connect React", "done": False}
]

def show_tasks(status_filter="all"):
    if status_filter == "all":
        for task in tasks:
            if task["done"]:
                print(f"[✓]{task["id"]}. {task["title"]}")
            else:
                print(f"[ ]{task["id"]}. {task["title"]}")
    elif status_filter=="pending":
        for task in tasks:
            if not task["done"]:
                print(f"[ ]{task["id"]}. {task["title"]}")
    else:
        print(f"enter valid filter{status_filter} is not a valid filter : 'all' or 'pending' ")

def complete_task(task_id):
    flag=0
    for task in tasks:
        if task["id"]==task_id:
            task["done"]=True
            flag=1
            print(f"task_id <{task_id}> is marked done")
            return
    if flag==0:
        print(f"task assigned with id {task_id} is not found")

def add_task(task):
    id=len(tasks)+1
    dist={"id":id,"title":task,"done":False}
    tasks.append(dist)
    for task in tasks:
            if task["done"]:
                print(f"[✓]{task["id"]}. {task["title"]}")
            else:
                print(f"[ ]{task["id"]}. {task["title"]}")
    


def main():
            while True:
               print("welcome user")
               print("Options\n1.Show Tasks\n2.Mark task complete\n3.Add Task\n4.Exit\nEnter in only numbers")
               try:
                   option = int(input("Enter your option: "))
               except ValueError:
                   print("Invalid input! Please enter a whole number.")
               if option==1:
                    print("'pending' or 'all'")
                    St_filter=input().lower()
                    show_tasks(St_filter)   
               elif option==2:
                    try:
                        id=int(input("Enter the task id you want to mark complete :"))
                    except ValueError as e:
                         print(e)
                    complete_task(id)
               elif option==3:
                    task=input("enter the task you want to add :")
                    add_task(task)

               elif option==4:
                    break

               else:
                   print("Invalid input! Please enter a valid option .")



if __name__ == "__main__":
    main()