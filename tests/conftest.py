"""Fixtures compartilhadas dos testes."""
import pytest

from src.app import create_app


@pytest.fixture
def app():
    application = create_app({"TESTING": True})
    yield application


@pytest.fixture
def client(app):
    return app.test_client()
