import random
import string
import requests
from lib.base_case import BaseCase
from lib.assertions import Assertions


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
        response = requests.post("https://playground.learnqa.ru/api/user/", data=data)
        user_id = self.get_json_value(response, "id")
        return user_id, data

    def login(self, email, password):
        response = requests.post(
            "https://playground.learnqa.ru/api/user/login",
            data={'email': email, 'password': password}
        )
        auth_sid = self.get_cookie(response, "auth_sid")
        token = self.get_header(response, "x-csrf-token")
        return auth_sid, token

    def test_edit_user_not_auth(self):
        response = requests.put(
            "https://playground.learnqa.ru/api/user/2",
            data={"firstName": "Changed"}
        )

        Assertions.assert_code_status(response, 400)
        Assertions.assert_json_value_by_name(
            response,
            "error",
            "Auth token not supplied",
            "Wrong error for edit without auth"
        )

    def test_edit_user_as_another_user(self):
        user_id, _ = self.create_user()
        _, other_data = self.create_user()
        auth_sid, token = self.login(other_data['email'], other_data['password'])

        response = requests.put(
            f"https://playground.learnqa.ru/api/user/{user_id}",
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

    def test_edit_email_without_at(self):
        user_id, user_data = self.create_user()
        auth_sid, token = self.login(user_data['email'], user_data['password'])

        response = requests.put(
            f"https://playground.learnqa.ru/api/user/{user_id}",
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

    def test_edit_short_firstname(self):
        user_id, user_data = self.create_user()
        auth_sid, token = self.login(user_data['email'], user_data['password'])

        response = requests.put(
            f"https://playground.learnqa.ru/api/user/{user_id}",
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
