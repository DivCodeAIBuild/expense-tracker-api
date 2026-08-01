from fastapi.testclient import TestClient
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.main import app
from fastapi.testclient import TestClient

client = TestClient(app)

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_get_expenses():
    response = client.get("/expenses")
    assert response.status_code == 200


def test_total_expenses():
    response = client.get("/expenses/total")
    assert response.status_code == 200


def test_filter_expenses():
    response = client.get("/expenses/filter?category=Food")
    assert response.status_code == 200