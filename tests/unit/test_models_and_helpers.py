import pytest
from datetime import date
from werkzeug.exceptions import BadRequest

from models import Task
from routes import format_date


pytestmark = pytest.mark.unit


def test_task_dictionary():
    task = Task(
        id=1,
        title="Study SQE",
        completed=False
    )

    result = task.to_dict()

    assert result["id"] == 1
    assert result["title"] == "Study SQE"
    assert result["completed"] is False
    assert result["deadline"] is None


def test_task_with_deadline():
    task = Task(
        id=2,
        title="Submit Project",
        deadline=date(2026, 12, 1),
        completed=False
    )

    assert task.to_dict()["deadline"] == "2026-12-01"


def test_completed_task():
    task = Task(
        id=3,
        title="Assignment",
        completed=True
    )

    assert task.to_dict()["completed"] is True


def test_single_character_title():
    task = Task(
        id=4,
        title="A",
        completed=False
    )

    assert task.to_dict()["title"] == "A"


def test_valid_date():
    result = format_date("2026-12-01")

    assert result == date(2026, 12, 1)


def test_empty_date():
    assert format_date("") is None


def test_missing_date():
    assert format_date(None) is None


def test_invalid_date_format():
    with pytest.raises(BadRequest):
        format_date("01-12-2026")


def test_invalid_calendar_date():
    with pytest.raises(BadRequest):
        format_date("2026-02-30")


def test_leap_year_date():
    result = format_date("2028-02-29")

    assert result == date(2028, 2, 29)
    