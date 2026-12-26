import os
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

APPLICATION_PATH = Path(__file__).resolve().parents[1] / "application"
sys.path.insert(0, str(APPLICATION_PATH))
os.environ["USER_MANAGEMENT_DATABASE_URL"] = "sqlite://"

import models  # noqa: E402
from database import Base  # noqa: E402
from main import app, get_db  # noqa: E402

test_engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)


@pytest.fixture
def client():
    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        with Session(test_engine) as db:
            yield db

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture
def user_payload():
    return {
        "email": "alex@example.com",
        "username": "alex",
        "first_name": "Alex",
        "last_name": "Smith",
        "gender": "unspecified",
        "country": "US",
        "isActive": True,
        "password": "test-password",
    }
