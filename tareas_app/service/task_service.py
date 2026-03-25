class Task:
    def __init__(self, id, title, description):
        self.id = id
        self.title = title
        self.description = description


class TaskService:

    def __init__(self):
        self.tasks = []
        self.counter = 1

    def get_all_task(self):
        return self.tasks

    def create_task(self, title, description):
        new_task = Task(self.counter, title, description)
        self.tasks.append(new_task)
        self.counter += 1