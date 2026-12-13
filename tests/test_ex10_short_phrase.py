import allure
from allure_commons.types import Severity


@allure.feature("Фраза")
@allure.story("Длина")
@allure.title("Фраза должна быть короче 15 символов")
@allure.severity(Severity.TRIVIAL)
@allure.tag("positive")
def test_short_phrase():
    phrase = input("Set a phrase: ")
    assert len(phrase) < 15, f"The phrase is not shorter than 15 characters. Length is {len(phrase)}"
#для запуска чтобы работал ввод в тестах нужен ключ -s пример python -m pytest -s tests/test_ex10_short_phrase.py
# из корня проекта .venv/bin/python -m pytest -s tests/test_ex10_short_phrase.py
