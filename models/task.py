
class Task:
    task_count = 0

    def __init__(self, title, description, task_id=None):
        if task_id is None:
            Task.task_count += 1
            self.task_id = Task.task_count
        else:
            self.task_id = task_id
            Task.task_count = max(Task.task_count, task_id)

        self.title = title
        self.description = description
        self.completed = False
        self.contributors = []

    def add_contributor(self, user):
        if user not in self.contributors:
            self.contributors.append(user)

    def mark_complete(self):
        self.completed = True

    def to_dict(self):
        return {
            "task_id": self.task_id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "contributors": [
                user.user_id for user in self.contributors
            ]
        }

    def __str__(self):
        status = "Completed" if self.completed else "Pending"
        return f"Task {self.task_id}: {self.title} [{status}]"
