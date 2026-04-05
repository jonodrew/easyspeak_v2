from collections.abc import Callable, Generator
from datetime import datetime
from typing import Any

import pytest
from flask import Flask

from app import create_app
from app import db as _db
from models import Club


class TestConfig:
    TESTING = True
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"  # in-memory DB
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = "test-secret"


@pytest.fixture(scope="session")
def app() -> Generator[Flask]:
    """Create and configure a new app instance for each test session."""
    app = create_app()
    app.config.from_object(TestConfig)
    with app.app_context():
        yield app


@pytest.fixture
def client(app, db):
    """A test client for the app."""
    return app.test_client()


@pytest.fixture(scope="function")
def db(app):
    """Create a new database for each test function."""
    _db.create_all()  # create tables
    yield _db
    _db.session.remove()
    _db.drop_all()  # drop tables after test


@pytest.fixture
def club_factory(db) -> Generator[Callable[..., Club], Any]:
    created_clubs = []

    def _create_club(specifics: dict[str, Any] | None = None):
        club = Club(
            name="Test Club",
            description="This is a test club.",
            founded=datetime.now(),
        )
        if specifics is not None:
            for key, value in specifics.items():
                setattr(club, key, value)
        db.session.add(club)
        db.session.flush()  # assign ID without committing
        created_clubs.append(club)
        return club

    yield _create_club

    db.session.rollback()


def test_club_page(client, club_factory):
    club = club_factory()
    response = client.get(f"/clubs/{club.id}")
    assert response.status_code == 200
