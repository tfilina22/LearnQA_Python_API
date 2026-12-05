import requests

URL = "https://playground.learnqa.ru/ajax/api/compare_query_type"
REQUEST_TYPES = ["GET", "POST", "PUT", "DELETE"]

def send_request(request_type, method_value):
    parameters = {"method": method_value}

    if request_type == "GET":
        response = requests.get(URL, params=parameters)
    elif request_type == "POST":
        response = requests.post(URL, data=parameters)
    elif request_type == "PUT":
        response = requests.put(URL, data=parameters)
    elif request_type == "DELETE":
        response = requests.delete(URL, data=parameters)

    return response


def print_result(step, request_type, method_value, response):
    print("Шаг", step)
    print("  Тип запроса (request_type):", request_type)
    print("  Передан method:", method_value)
    print("  Код ответа:", response.status_code)
    print("  Ответ сервера:", response.text)
    print("")


def step_1_request_without_method():
    """Шаг 1: запрос без параметра method."""
    response = requests.get(URL)

    print_result(1, "GET", "не передан", response)


def step_2_request_not_from_list():
    """Шаг 2: запрос типа, которого нет в списке (HEAD)."""
    response = requests.head(URL)

    print_result(2, "HEAD", "не передан", response)


def step_3_correct_method():
    """Шаг 3: запрос с правильным значением method."""
    response = send_request("POST", "POST")

    print_result(3, "POST", "POST", response)


def step_4_all_combinations():
    """Шаг 4: все сочетания типа запроса и значения method."""
    for request_type in REQUEST_TYPES:
        for method_value in REQUEST_TYPES:
            response = send_request(request_type, method_value)

            print_result(4, request_type, method_value, response)


step_1_request_without_method()
step_2_request_not_from_list()
step_3_correct_method()
step_4_all_combinations()
