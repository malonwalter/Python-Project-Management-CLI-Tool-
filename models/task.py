class Task:
    """Represents a task in a project."""

    id_counter = 1

    def __init__(self, title, assigned_to=None):
        self.id = Task.id_counter
        Task.id_counter += 1

        self.title = title
        self.status = "Pending"
        self.assigned_to = assigned_to

    def mark_complete(self):
        self.status = "Completed"

    def __str__(self):
        return f"{self.title} [{self.status}]"