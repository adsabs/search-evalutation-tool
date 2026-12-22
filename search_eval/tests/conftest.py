"""Test wiring.

Runs against Postgres when TEST_DATABASE_URI is set (as in CI), otherwise
against a throwaway SQLite file, so the suite runs anywhere.
"""

import os

import pytest

from search_eval.app import create_app
from search_eval.models import Base


@pytest.fixture
def app(tmp_path):
    uri = os.environ.get("TEST_DATABASE_URI") or f"sqlite:///{tmp_path / 'test.db'}"
    app = create_app(SQLALCHEMY_DATABASE_URI=uri, ENV="testing", LOG_STDOUT=False)
    app.config["TESTING"] = True
    with app.app_context():
        Base.metadata.drop_all(app.db.engine)
        Base.metadata.create_all(app.db.engine)
    yield app
    with app.app_context():
        app.db.session.remove()
        Base.metadata.drop_all(app.db.engine)


@pytest.fixture
def client(app):
    return app.test_client()
