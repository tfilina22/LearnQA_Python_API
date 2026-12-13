import allure
from allure_commons.types import Severity

from lib.base_case import BaseCase
from lib.my_requests import MyRequests


@allure.feature("Cookie")
class TestEx11HomeworkCookie(BaseCase):
    @allure.story("Домашка")
    @allure.title("В ответе приходит cookie с домашкой")
    @allure.severity(Severity.MINOR)
    @allure.tag("positive")
    def test_homework_cookie(self):
        response = MyRequests.get("/api/homework_cookie")
        print(response.cookies)

        cookie_value = self.get_cookie(response, "HomeWork")
        assert cookie_value == "hw_value"
