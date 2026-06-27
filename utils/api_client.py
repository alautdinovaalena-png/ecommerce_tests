import requests
from config.config import BASE_URL

class APIClient:
    def __init__(self, token=None):
        self.base_url = BASE_URL
        self.token = token
        self.headers = {"Content-Type": "application/json"}
        if token:
            self.headers["x-auth-token"] = token

    def register(self, name, email, password):
        payload = {"name": name, "email": email, "password": password}
        return requests.post(f"{self.base_url}/users/register", json=payload)

    def login(self, email, password):
        payload = {"email": email, "password": password}
        return requests.post(f"{self.base_url}/users/login", json=payload)

    def create_note(self, title, description, category):
        payload = {"title": title, "description": description, "category": category}
        return requests.post(f"{self.base_url}/notes", json=payload, headers=self.headers)

    def get_notes(self):
        return requests.get(f"{self.base_url}/notes", headers=self.headers)

    def delete_note(self, note_id):
        return requests.delete(f"{self.base_url}/notes/{note_id}", headers=self.headers)