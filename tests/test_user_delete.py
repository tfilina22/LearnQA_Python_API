import random
import string

import allure
from allure_commons.types import Severity

from lib.base_case import BaseCase
from lib.assertions import Assertions
from lib.my_requests import MyRequests


@allure.feature("Удаление")
class TestUserDelete(BaseCase):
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

    @allure.story("Пользователь с id 2")
    @allure.title("Пользователя с id 2 удалить нельзя")
    @allure.severity(Severity.BLOCKER)
    @allure.tag("negative", "security")
    def test_delete_user_id_2(self):
        data = {
            'email': 'vinkotov@example.com',
            'password': '1234'
        }
        auth_sid, token = self.login(data['email'], data['password'])

        response = MyRequests.delete(
            "/api/user/2",
            headers={"x-csrf-token": token},
            cookies={"auth_sid": auth_sid}
        )

        Assertions.assert_code_status(response, 400)
        Assertions.assert_json_value_by_name(
            response,
            "error",
            "Please, do not delete test users with ID 1, 2, 3, 4 or 5.",
            "User with id 2 was deleted or wrong error"
        )

    @allure.story("Свой аккаунт")
    @allure.title("Свой аккаунт удаляется, и потом его уже не найти")
    @allure.severity(Severity.CRITICAL)
    @allure.tag("positive", "smoke")
    def test_delete_just_created_user(self):
        user_id, user_data = self.create_user()
        auth_sid, token = self.login(user_data['email'], user_data['password'])

        response = MyRequests.delete(
            f"/api/user/{user_id}",
            headers={"x-csrf-token": token},
            cookies={"auth_sid": auth_sid}
        )

        Assertions.assert_code_status(response, 200)
        Assertions.assert_json_value_by_name(
            response,
            "success",
            "!",
            "User was not deleted"
        )

        response_get = MyRequests.get(f"/api/user/{user_id}")

        Assertions.assert_code_status(response_get, 404)
        assert response_get.text == "User not found", f"Unexpected response text '{response_get.text}'"

    @allure.story("Чужой аккаунт")
    @allure.title("Чужой аккаунт удалить нельзя")
    @allure.severity(Severity.BLOCKER)
    @allure.tag("negative", "security")
    def test_delete_user_as_another_user(self):
        user_id, _ = self.create_user()
        _, other_data = self.create_user()
        auth_sid, token = self.login(other_data['email'], other_data['password'])

        response = MyRequests.delete(
            f"/api/user/{user_id}",
            headers={"x-csrf-token": token},
            cookies={"auth_sid": auth_sid}
        )

        Assertions.assert_code_status(response, 400)
        Assertions.assert_json_value_by_name(
            response,
            "error",
            "This user can only delete their own account.",
            "Wrong error for delete by another user"
        )
