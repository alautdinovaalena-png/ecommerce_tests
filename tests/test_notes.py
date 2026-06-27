import allure
import pytest
from utils.api_client import APIClient
from config.config import TEST_USER

@allure.epic("Notes API")
@allure.feature("CRUD операции")
class TestNotes:

    @allure.story("Создание заметки")
    @allure.title("Создание заметки с валидными данными")
    def test_create_note(self):
        with allure.step("Регистрация пользователя"):
            client = APIClient()
            register_response = client.register(**TEST_USER)
            assert register_response.status_code in [201, 409]

        with allure.step("Логин и получение токена"):
            login_response = client.login(TEST_USER["email"], TEST_USER["password"])
            assert login_response.status_code == 200
            token = login_response.json()["data"]["token"]

        with allure.step("Создание заметки с токеном"):
            auth_client = APIClient(token)
            note_response = auth_client.create_note("Ноутбук", "2", "Home")
            assert note_response.status_code == 200
            assert "id" in note_response.json()["data"]

        with allure.step("Проверка, что заметка появилась в списке"):
            notes_response = auth_client.get_notes()
            assert notes_response.status_code == 200
            notes = notes_response.json()["data"]
            assert any(note["title"] == "Ноутбук" for note in notes)