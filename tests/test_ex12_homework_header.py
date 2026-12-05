import requests

from lib.base_case import BaseCase

class TestEx12HomeworkHeader(BaseCase):
    def test_homework_header(self):
        response = requests.get("https://playground.learnqa.ru/api/homework_header")
        print(response.headers)

        header_value = self.get_header(response, "x-secret-homework-header")
        assert header_value == "Some secret value"
