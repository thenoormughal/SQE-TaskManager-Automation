import os
import threading
import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from werkzeug.serving import make_server

from models import Base
import services
from services import TaskService


# Isolated database fixture
@pytest.fixture
def test_db(tmp_path, monkeypatch):
    database_path = tmp_path / "test_tasks.db"

    engine = create_engine(
        f"sqlite:///{database_path.as_posix()}",
        connect_args={"check_same_thread": False}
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


# Service fixture
@pytest.fixture
def task_service(test_db):
    return TaskService()


# Automatic Flask test server
@pytest.fixture
def live_server(test_db):
    from app import create_app

    app = create_app()
    app.config["TESTING"] = True

    server = make_server(
        "127.0.0.1",
        0,
        app
    )

    thread = threading.Thread(
        target=server.serve_forever,
        daemon=True
    )

    thread.start()

    yield f"http://127.0.0.1:{server.server_port}"

    server.shutdown()
    thread.join(timeout=5)
    server.server_close()


# Selenium browser fixture
@pytest.fixture
def driver(live_server):
    options = Options()

    options.add_argument("--window-size=1440,900")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--no-sandbox")

    if os.getenv("CI") == "true":
        options.add_argument("--headless=new")

    browser = webdriver.Chrome(options=options)

    browser.set_page_load_timeout(60)

    yield browser

    browser.quit()


# Reusable Task Page fixture
@pytest.fixture
def task_page(driver, live_server):
    from pages.task_page import TaskPage

    page = TaskPage(driver)
    page.open(live_server)
    page.find(page.TITLE_INPUT)

    return page