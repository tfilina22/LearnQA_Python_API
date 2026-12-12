import pytest
import requests

from lib.base_case import BaseCase


class TestEx15CreateUser(BaseCase):
    url = "https://playground.learnqa.ru/api/user/"
    missing_fields = [
        "username",
        "firstName",
        "lastName",
        "email",
        "password",
    ]

    def registration_data(self, email="vinkotov@example.com"):
        return {
            "username": "learnqa",
            "firstName": "learnqa",
            "lastName": "learnqa",
            "email": email,
            "password": "1234",
        }

    def test_create_user_with_incorrect_email(self):
        data = self.registration_data(email="vinkotovexample.com")

        response = requests.post(self.url, data=data)

        assert response.status_code == 400, f"Unexpected status code {response.status_code}"
        assert response.text == "Invalid email format", f"Unexpected response text '{response.text}'"

    @pytest.mark.parametrize("missing_field", missing_fields)
    def test_create_user_without_field(self, missing_field):
        data = self.registration_data()
        data.pop(missing_field)

        response = requests.post(self.url, data=data)

        assert response.status_code == 400, f"Unexpected status code {response.status_code}"
        expected_text = f"The following required params are missed: {missing_field}"
        assert response.text == expected_text, f"Unexpected response text '{response.text}'"

    def test_create_user_with_short_name(self):
        data = self.registration_data()
        data["firstName"] = "a"

        response = requests.post(self.url, data=data)

        assert response.status_code == 400, f"Unexpected status code {response.status_code}"
        assert response.text == "The value of 'firstName' field is too short", (
            f"Unexpected response text '{response.text}'"
        )

    def test_create_user_with_long_name(self):
        data = self.registration_data()
        data["firstName"] = "a" * 251

        response = requests.post(self.url, data=data)

        assert response.status_code == 400, f"Unexpected status code {response.status_code}"
        assert response.text == "The value of 'firstName' field is too long", (
            f"Unexpected response text '{response.text}'"
        )
