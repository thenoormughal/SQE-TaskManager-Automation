import pytest

pytestmark = pytest.mark.ui


# UI01 - Homepage loading
def test_homepage_loads(task_page):
    assert "Task Manager" in task_page.get_heading()

    assert task_page.find(
        task_page.TITLE_INPUT
    ).is_displayed()


# UI02 - Add a new task
def test_add_new_task(task_page):
    title = "Prepare SQE Project"

    task_page.add_task(title)

    assert task_page.task_exists(title)


# UI03 - Empty task validation
def test_empty_task_submission(task_page):
    task_page.add_task("Existing Task")

    before = task_page.get_task_titles()

    task_page.submit_empty_task()

    input_field = task_page.find(
        task_page.TITLE_INPUT
    )

    assert input_field.get_property("validity")[
        "valueMissing"
    ] is True

    assert task_page.get_task_titles() == before


# UI04 - Edit existing task
def test_edit_existing_task(task_page):
    old_title = "Old Assignment"
    new_title = "Updated Assignment"

    task_page.add_task(old_title)
    task_page.edit_task(old_title, new_title)

    assert task_page.task_exists(new_title)
    assert not task_page.task_exists(old_title)


# UI05 - Complete task
def test_mark_task_completed(task_page):
    title = "Complete SQE Assignment"

    task_page.add_task(title)
    task_page.complete_task(title)

    assert task_page.is_completed(title)


# UI06 - Delete task
def test_delete_existing_task(task_page):
    title = "Temporary Task"

    task_page.add_task(title)
    task_page.delete_task(title)

    assert not task_page.task_exists(title)


# UI07 - Multiple tasks
def test_add_multiple_tasks(task_page):
    titles = [
        "SQE Viva",
        "IS Assignment",
        "SNTP Presentation"
    ]

    for title in titles:
        task_page.add_task(title)

    assert len(task_page.get_task_titles()) == 3

    for title in titles:
        assert task_page.task_exists(title)


# UI08 - Data persistence
def test_task_persistence_after_refresh(task_page):
    title = "Persistent Task"

    task_page.add_task(title)
    task_page.refresh()

    task_page.wait.until(
        lambda driver: task_page.task_exists(title)
    )

    assert task_page.task_exists(title)