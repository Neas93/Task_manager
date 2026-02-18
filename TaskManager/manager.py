from tasks import Task

class TaskManager:
    def __init__(self):
        self.tasks = []
        self.users = []

    def add_user(self, user):
        self.users.append(user)

    def create_task(self, title, description):
        task = Task(title, description)
        self.tasks.append(task)
        return task

    def assign_task(self, task, user):
        if user in self.users:
            task.assign_to(user)
            print("-" * 40)
            print(f"Task '{task.title}' assigned to {user}.")
            print(f"[Notification] {user.name} ({user.mail}) has been notified about the assignment.")
            print("-" * 40)
        else:
            print(f"User {user} not found")

    def unassign_task(self, task):
        if task.assigned_to is not None:
            print(f"Task '{task.title}' unassigned from {task.assigned_to}.")
            task.assigned_to = None
        else:
            print(f"Task '{task.title}' is already unassigned.")

    def complete_task(self, task):
        task.mark_completed()

    def remove_task(self, task):
        if task in self.tasks:
            self.tasks.remove(task)
            print(f"Task '{task.title}' removed.")
        else:
            print("Task not found.")

    def display_tasks(self):
        if not self.tasks:
            print("No tasks available.")
            return

        priority_order = {"High": 3, "Medium": 2, "Low": 1}
        sorted_tasks = sorted(self.tasks, key=lambda t: priority_order[t.priority], reverse=True)

        for task in sorted_tasks:
            print(task)
            print("-" * 40)

    def display_user_tasks(self, user):
        task_found = False
        for task in self.tasks:
            if task.assigned_to == user:
                print(task)
                print("-" * 40)
                task_found = True
        if not task_found:
            print(f"No tasks assigned to {user}.")
