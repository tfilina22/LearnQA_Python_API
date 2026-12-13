import allure
import pytest
from allure_commons.types import Severity

from lib.base_case import BaseCase
from lib.my_requests import MyRequests


@allure.feature("Регистрация")
class TestEx15CreateUser(BaseCase):
    url = "/api/user/"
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

    @allure.story("Кривой email")
    @allure.title("С email без @ зарегистрироваться не выйдет")
    @allure.severity(Severity.NORMAL)
    @allure.tag("negative", "validation")
    def test_create_user_with_incorrect_email(self):
        data = self.registration_data(email="vinkotovexample.com")

        response = MyRequests.post(self.url, data=data)

        assert response.status_code == 400, f"Unexpected status code {response.status_code}"
        assert response.text == "Invalid email format", f"Unexpected response text '{response.text}'"

    @pytest.mark.parametrize("missing_field", missing_fields)
    @allure.story("Не все поля")
    @allure.title("Без поля {missing_field} регистрация не проходит")
    @allure.severity(Severity.NORMAL)
    @allure.tag("negative", "validation")
    def test_create_user_without_field(self, missing_field):
        data = self.registration_data()
        data.pop(missing_field)

        response = MyRequests.post(self.url, data=data)

        assert response.status_code == 400, f"Unexpected status code {response.status_code}"
        expected_text = f"The following required params are missed: {missing_field}"
        assert response.text == expected_text, f"Unexpected response text '{response.text}'"

    @allure.story("Длина имени")
    @allure.title("Имя из одной буквы для регистрации слишком короткое")
    @allure.severity(Severity.NORMAL)
    @allure.tag("negative", "validation")
    def test_create_user_with_short_name(self):
        data = self.registration_data()
        data["firstName"] = "a"

        response = MyRequests.post(self.url, data=data)

        assert response.status_code == 400, f"Unexpected status code {response.status_code}"
        assert response.text == "The value of 'firstName' field is too short", (
            f"Unexpected response text '{response.text}'"
        )

    @allure.story("Длина имени")
    @allure.title("Имя длиннее 250 символов для регистрации не подходит")
    @allure.severity(Severity.NORMAL)
    @allure.tag("negative", "validation")
    def test_create_user_with_long_name(self):
        data = self.registration_data()
        data["firstName"] = "a" * 251

        response = MyRequests.post(self.url, data=data)

        assert response.status_code == 400, f"Unexpected status code {response.status_code}"
        assert response.text == "The value of 'firstName' field is too long", (
            f"Unexpected response text '{response.text}'"
        )
