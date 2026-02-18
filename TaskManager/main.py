from manager import TaskManager
from users import User

if __name__ == "__main__":
    manager = TaskManager()

#user-info
    user1 = User("Peter", "peter@mail.dk")
    user2 = User("Mike", "mike@mail.dk")

#Add users
    manager.add_user(user1)
    manager.add_user(user2)

#Create tasks
    task1 = manager.create_task("Laundry", "Wash clothes")
    task2 = manager.create_task("Homework", "Finish Python project")
    task3 = manager.create_task("Carwash", "Clean wheels")
    task4 = manager.create_task("Shopping", "Buy groceries")

#Set priority on tasks
    task1.set_priority("High")
    task2.set_priority("Medium")
    task3.set_priority("Low")
    task4.set_priority("High")

#Assign tasks to users
    manager.assign_task(task1, user2)
    manager.assign_task(task2, user1)
    manager.assign_task(task3, user2)
    manager.assign_task(task4, user1)

#Complete tasks
    manager.complete_task(task1)
    manager.complete_task(task4)

#Remove tasks
    manager.remove_task(task2)

    print("\n=== All Tasks Sorted by Priority ===")
    manager.display_tasks()

    manager.unassign_task(task3)

    print(f"\n=== Tasks for {user1} ===")
    manager.display_user_tasks(user1)

    print(f"\n=== Tasks for {user2} ===")
    manager.display_user_tasks(user2)
