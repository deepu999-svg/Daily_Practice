


class Todoitem:
    users = 0

    def __init__(self, task="e-task", user="jhon-doe"):
        self._tasks = []
        Todoitem.users += 1
        self.name = user
        self.id = 0
        if task != "e-task":
            self.id += 1
            self._tasks.append({"id": self.id, "title": task, "done": False})

    def mark_comp(self, id):
        for task in self._tasks:
            if task["id"] == id:
                task["done"] = True

    def show_tasks(self):
        print(f"tasks of User {self.name} :")
        for task in self._tasks:
            mark = "✓" if task["done"] else "x"
            print(f"{mark} {task['id']}. {task['title']}")

    def add_task(self, task):
        self.id += 1
        self._tasks.append({"id": self.id, "title": task, "done": False})


class Admin(Todoitem):
    def __init__(self, task="e-task"):
        super().__init__(task, user="admin")

    def del_task(self, cus, id):
        if isinstance(cus, Todoitem):
            for task in cus._tasks:
                if task["id"] == id:
                    cus._tasks.remove(task)
                    print(f"task with id no <{id}> has been removed")
                    return
            print(f"task with id {id} has not been found")



user1 = Todoitem("go to walking", "deepak")
user2 = Todoitem("go to wash room", "farooq")
user1.add_task("go to sleep")
#lets go
admin1 = Admin()
admin1.del_task(user1, 1)  
admin1.del_task(user1, 9)  
user1.show_tasks()
