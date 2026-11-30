import pytest
from datetime import date
from services import TaskNotFoundError


pytestmark = pytest.mark.service


def test_create_task(task_service):
    task = task_service.create_task("Study SQE")

    assert task.id is not None
    assert task.title == "Study SQE"
    assert task.completed is False


def test_create_task_with_deadline(task_service):
    deadline = date(2026, 12, 1)

    task = task_service.create_task(
        title="Submit Project",
        deadline=deadline
    )

    assert task.deadline == deadline


def test_get_existing_task(task_service):
    created = task_service.create_task("Viva")

    result = task_service.get_task(created.id)

    assert result.id == created.id
    assert result.title == "Viva"


def test_get_missing_task(task_service):
    with pytest.raises(TaskNotFoundError):
        task_service.get_task(99999)


def test_update_task_title(task_service):
    task = task_service.create_task("Old Title")

    updated = task_service.update_task(
        task.id,
        title="New Title"
    )

    assert updated.title == "New Title"


def test_complete_task(task_service):
    task = task_service.create_task("Assignment")

    updated = task_service.update_task(
        task.id,
        completed=True
    )

    assert updated.completed is True


def test_reopen_completed_task(task_service):
    task = task_service.create_task(
        "Assignment",
        completed=True
    )

    updated = task_service.update_task(
        task.id,
        completed=False
    )

    assert updated.completed is False


def test_delete_task(task_service):
    task = task_service.create_task("Delete Me")

    task_service.delete_task(task.id)

    with pytest.raises(TaskNotFoundError):
        task_service.get_task(task.id)


def test_multiple_tasks(task_service):
    task_service.create_task("Task One")
    task_service.create_task("Task Two")
    task_service.create_task("Task Three")

    tasks = task_service.get_all_tasks()

    assert len(tasks) == 3


def test_delete_missing_task(task_service):
    with pytest.raises(TaskNotFoundError):
        task_service.delete_task(99999)