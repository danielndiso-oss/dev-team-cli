class BaseEntity:
    """Base class giving every object a read-only unique ID."""
    def __init__(self, entity_id: int):
        self._id = entity_id

    @property
    def id(self) -> int:
        return self._id


class Task(BaseEntity):
    """Represents a single task inside a project."""
    def __init__(self, task_id: int, title: str, completed: bool = False):
        super().__init__(task_id)
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty.")
        self.title = title.strip()
        self.completed = completed

    def mark_complete(self):
        self.completed = True

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "completed": self.completed,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        return cls(
            task_id=data["id"],
            title=data["title"],
            completed=data.get("completed", False),
        )


class Project(BaseEntity):
    """Represents a project that belongs to a user and holds tasks."""
    def __init__(self, project_id: int, title: str, tasks=None):
        super().__init__(project_id)
        if not title or not title.strip():
            raise ValueError("Project title cannot be empty.")
        self.title = title.strip()
        self.tasks = tasks if tasks is not None else []

    def add_task(self, title: str) -> Task:
        next_id = max((t.id for t in self.tasks), default=0) + 1
        task = Task(next_id, title)
        self.tasks.append(task)
        return task

    def get_task(self, title: str):
        for task in self.tasks:
            if task.title.lower() == title.lower():
                return task
        return None

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "tasks": [t.to_dict() for t in self.tasks],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Project":
        tasks = [Task.from_dict(t) for t in data.get("tasks", [])]
        return cls(project_id=data["id"], title=data["title"], tasks=tasks)


class User(BaseEntity):
    """Represents a developer who owns one or more projects."""
    def __init__(self, user_id: int, name: str, projects=None):
        super().__init__(user_id)
        if not name or not name.strip():
            raise ValueError("User name cannot be empty.")
        self.name = name.strip()
        self.projects = projects if projects is not None else []

    def add_project(self, title: str) -> Project:
        next_id = max((p.id for p in self.projects), default=0) + 1
        project = Project(next_id, title)
        self.projects.append(project)
        return project

    def get_project(self, title: str):
        for project in self.projects:
            if project.title.lower() == title.lower():
                return project
        return None

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "projects": [p.to_dict() for p in self.projects],
        }

    @classmethod
    def from_dict(cls, data: dict) -> "User":
        projects = [Project.from_dict(p) for p in data.get("projects", [])]
        return cls(user_id=data["id"], name=data["name"], projects=projects)
