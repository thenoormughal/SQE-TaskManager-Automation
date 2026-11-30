import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from models import Base
import services
from services import TaskService


@pytest.fixture
def test_db(tmp_path, monkeypatch):
    database_path = tmp_path / "test_tasks.db"

    engine = create_engine(
        f"sqlite:///{database_path.as_posix()}"
    )

    Base.metadata.create_all(bind=engine)

    TestSession = sessionmaker(
        bind=engine,
        autoflush=False,
        expire_on_commit=False
    )

    monkeypatch.setattr(
        services,
        "SessionLocal",
        TestSession
    )

    yield TestSession

    engine.dispose()


@pytest.fixture
def task_service(test_db):
    return TaskService()