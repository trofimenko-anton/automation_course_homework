import pytest
import uuid
from api_client import ProjectApiClient


def unique_title(base="Test"):
    return f"{base}-{uuid.uuid4().hex[:8]}"


# ----------------- Фикстуры -----------------

@pytest.fixture
def created_project():
    client = ProjectApiClient()
    title = unique_title("FixtureProject")
    create_resp = client.create_project(title)
    assert create_resp.status_code == 201, "Не удалось создать проект"
    project_id = create_resp.json()["id"]

    get_resp = client.get_project(project_id)
    assert get_resp.status_code == 200
    full_data = get_resp.json()

    yield project_id, full_data

    # очистка
    client.delete_project(project_id)


@pytest.fixture
def client():
    return ProjectApiClient()


# ----------------- Позитивные тесты -----------------

def test_create_project_positive(client):
    title = unique_title("PositivePost")
    create_resp = client.create_project(title)
    assert create_resp.status_code == 201
    project_id = create_resp.json()["id"]
    assert project_id

    get_resp = client.get_project(project_id)
    assert get_resp.status_code == 200
    data = get_resp.json()
    assert data["id"] == project_id
    assert data["title"] == title
    assert "timestamp" in data

    # очистка
    client.delete_project(project_id)


def test_get_project_positive(client, created_project):
    project_id, expected = created_project
    resp = client.get_project(project_id)
    assert resp.status_code == 200
    data = resp.json()
    assert data["id"] == project_id
    assert data["title"] == expected["title"]


def test_update_project_positive(client, created_project):
    project_id, _ = created_project
    new_title = unique_title("Updated")
    resp = client.update_project(project_id, title=new_title)
    assert resp.status_code == 200
    assert resp.json()["id"] == project_id

    get_resp = client.get_project(project_id)
    assert get_resp.json()["title"] == new_title


# ----------------- Негативные тесты -----------------

def test_create_project_empty_title_negative(client):
    resp = client.create_project("")
    assert resp.status_code == 400
    error = resp.json().get("error") or resp.json().get("message", "")
    assert error


def test_get_nonexistent_project_negative(client):
    fake_id = "00000000-0000-0000-0000-000000000000"
    resp = client.get_project(fake_id)
    assert resp.status_code == 404
    error = resp.json().get("error") or resp.json().get("message", "")
    assert error


def test_update_nonexistent_project_negative(client):
    fake_id = "11111111-1111-1111-1111-111111111111"
    resp = client.update_project(fake_id, title="Рандомное название")
    assert resp.status_code == 404
    error = resp.json().get("error") or resp.json().get("message", "")
    assert error
