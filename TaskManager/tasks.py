class Task:
    def __init__(self, title, description):
        self.title = title
        self.description = description
        self.assigned_to = None
        self.completed = False
        self.priority = "Medium"  # default priority

    def assign_to(self, user):
        self.assigned_to = user

    def mark_completed(self):
        self.completed = True

    def set_priority(self, level):
        """Sæt prioritet: 'Low', 'Medium' eller 'High'"""
        if level in ["Low", "Medium", "High"]:
            self.priority = level
            print(f"Priority of '{self.title}' set to {self.priority}.")
        else:
            print("Invalid priority. Use 'Low', 'Medium' or 'High'.")

    def __str__(self):
        status = "Completed" if self.completed else "Pending"
        assigned = f"Assigned to: {self.assigned_to}" if self.assigned_to else "Unassigned"
        return (
            f"Task: {self.title}\n"
            f"Description: {self.description}\n"
            f"Status: {status}\n"
            f"Priority: {self.priority}\n"
            f"{assigned}"
        )
