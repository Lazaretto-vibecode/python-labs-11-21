class TaskService:
    def __init__(self):
        self.tasks = []
    def add(self, title):
        title = title.strip()
        if not title:
            raise ValueError("Название не может быть пустым")
        self.tasks.append({"title": title, "done": False})
        return self.tasks[-1]
    def complete(self, index):
        self.tasks[index]["done"] = True
    def delete(self, index):
        return self.tasks.pop(index)
    def notify(self, sender):
        sender(f"Задач: {len(self.tasks)}")
