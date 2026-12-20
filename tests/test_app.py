import pytest
from models.entities import User, Project, Task
from utils.storage import load_users, save_users


def test_user_project_task_relationships():
    user = User(1, "Maya")
    project = user.add_project("Budget App")
    task = project.add_task("Add expense tracker")

    assert user.get_project("Budget App") is project
    assert project.get_task("Add expense tracker") is task
    assert task.completed is False

    task.mark_complete()
    assert task.completed is True


def test_empty_names_raise_error():
    with pytest.raises(ValueError):
        User(1, "   ")
    with pytest.raises(ValueError):
        Project(1, "")
    with pytest.raises(ValueError):
        Task(1, "")


def test_storage_save_and_load(tmp_path):
    test_file = tmp_path / "test_data.json"
    user = User(1, "Leo")
    proj = user.add_project("Habit Tracker")
    proj.add_task("Build streak counter")

    save_users([user], str(test_file))
    loaded = load_users(str(test_file))

    assert len(loaded) == 1
    assert loaded[0].name == "Leo"
    assert loaded[0].projects[0].title == "Habit Tracker"
    assert loaded[0].projects[0].tasks[0].title == "Build streak counter"
