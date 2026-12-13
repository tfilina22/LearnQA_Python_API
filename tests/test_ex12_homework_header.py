import allure
from allure_commons.types import Severity

from lib.base_case import BaseCase
from lib.my_requests import MyRequests

@allure.feature("Заголовок")
class TestEx12HomeworkHeader(BaseCase):
    @allure.story("Домашка")
    @allure.title("В ответе есть секретный заголовок с домашкой")
    @allure.severity(Severity.MINOR)
    @allure.tag("positive")
    def test_homework_header(self):
        response = MyRequests.get("/api/homework_header")
        print(response.headers)

        header_value = self.get_header(response, "x-secret-homework-header")
        assert header_value == "Some secret value"
