import random
import string

import allure
from allure_commons.types import Severity

from lib.base_case import BaseCase
from lib.assertions import Assertions
from lib.my_requests import MyRequests


@allure.feature("Редактирование")
class TestUserEdit(BaseCase):
    def create_user(self):
        suffix = "".join(random.choices(string.ascii_lowercase, k=8))
        data = {
            'username': 'learnqa',
            'firstName': 'learnqa',
            'lastName': 'learnqa',
            'email': f"learnqa{suffix}@example.com",
            'password': '1234'
        }
        response = MyRequests.post("/api/user/", data=data)
        user_id = self.get_json_value(response, "id")
        return user_id, data

    def login(self, email, password):
        response = MyRequests.post(
            "/api/user/login",
            data={'email': email, 'password': password}
        )
        auth_sid = self.get_cookie(response, "auth_sid")
        token = self.get_header(response, "x-csrf-token")
        return auth_sid, token

    @allure.story("Без входа")
    @allure.title("Без входа данные пользователя не меняются")
    @allure.severity(Severity.CRITICAL)
    @allure.tag("negative", "security")
    def test_edit_user_not_auth(self):
        response = MyRequests.put(
            "/api/user/2",
            data={"firstName": "Changed"}
        )

        Assertions.assert_code_status(response, 400)
        Assertions.assert_json_value_by_name(
            response,
            "error",
            "Auth token not supplied",
            "Wrong error for edit without auth"
        )

    @allure.story("Чужой пользователь")
    @allure.title("Чужому пользователю данные не поменять")
    @allure.severity(Severity.BLOCKER)
    @allure.tag("negative", "security")
    def test_edit_user_as_another_user(self):
        user_id, _ = self.create_user()
        _, other_data = self.create_user()
        auth_sid, token = self.login(other_data['email'], other_data['password'])

        response = MyRequests.put(
            f"/api/user/{user_id}",
            headers={"x-csrf-token": token},
            cookies={"auth_sid": auth_sid},
            data={"firstName": "Changed"}
        )

        Assertions.assert_code_status(response, 400)
        Assertions.assert_json_value_by_name(
            response,
            "error",
            "This user can only edit their own data.",
            "Wrong error for edit by another user"
        )

    @allure.story("Свой email")
    @allure.title("Свой email нельзя заменить на адрес без @")
    @allure.severity(Severity.NORMAL)
    @allure.tag("negative", "validation")
    def test_edit_email_without_at(self):
        user_id, user_data = self.create_user()
        auth_sid, token = self.login(user_data['email'], user_data['password'])

        response = MyRequests.put(
            f"/api/user/{user_id}",
            headers={"x-csrf-token": token},
            cookies={"auth_sid": auth_sid},
            data={"email": "learnqaexample.com"}
        )

        Assertions.assert_code_status(response, 400)
        Assertions.assert_json_value_by_name(
            response,
            "error",
            "Invalid email format",
            "Wrong error for email without @"
        )

    @allure.story("Своё имя")
    @allure.title("Своё имя нельзя сделать из одной буквы")
    @allure.severity(Severity.NORMAL)
    @allure.tag("negative", "validation")
    def test_edit_short_firstname(self):
        user_id, user_data = self.create_user()
        auth_sid, token = self.login(user_data['email'], user_data['password'])

        response = MyRequests.put(
            f"/api/user/{user_id}",
            headers={"x-csrf-token": token},
            cookies={"auth_sid": auth_sid},
            data={"firstName": "a"}
        )

        Assertions.assert_code_status(response, 400)
        Assertions.assert_json_value_by_name(
            response,
            "error",
            "The value for field `firstName` is too short",
            "Wrong error for short firstName"
        )
