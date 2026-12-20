
class Project:
    project_count = 0

    def __init__(self, name, description, owner, project_id=None):
        if project_id is None:
            Project.project_count += 1
            self.project_id = Project.project_count
        else:
            self.project_id = project_id
            Project.project_count = max(Project.project_count, project_id)

        self.name = name
        self.description = description
        self.owner = owner
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def get_tasks(self):
        return self.tasks

    def to_dict(self):
        return {
            "project_id": self.project_id,
            "name": self.name,
            "description": self.description,
            "owner_id": self.owner.user_id,
            "tasks": [
                task.task_id for task in self.tasks
            ]
        }

    def __str__(self):
        return f"Project {self.project_id}: {self.name}"
