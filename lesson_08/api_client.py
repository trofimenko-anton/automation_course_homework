import requests
from config import BASE_URL, API_TOKEN


class ProjectApiClient:
    def __init__(self):
        self.base_url = BASE_URL
        self.headers = {
            "Authorization": f"Bearer {API_TOKEN}",
            "Content-Type": "application/json"
        }

    def create_project(self, title, users=None):
        url = f"{self.base_url}/projects"
        body = {"title": title}
        if users is not None:
            body["users"] = users
        return requests.post(url, headers=self.headers, json=body)

    def get_project(self, project_id):
        url = f"{self.base_url}/projects/{project_id}"
        return requests.get(url, headers=self.headers)

    def update_project(self, project_id, title=None, users=None):
        url = f"{self.base_url}/projects/{project_id}"
        body = {}
        if title is not None:
            body["title"] = title
        if users is not None:
            body["users"] = users
        return requests.put(url, headers=self.headers, json=body)

    def delete_project(self, project_id):
        """Вспомогательный метод для очистки после тестов (не тестируется)."""
        url = f"{self.base_url}/projects/{project_id}"
        return requests.delete(url, headers=self.headers)
