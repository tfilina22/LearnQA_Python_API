import requests
import time

URL = "https://playground.learnqa.ru/ajax/api/longtime_job"

response = requests.get(URL)
print("Шаг 1. Создание задачи")
print("  Код ответа:", response.status_code)
print("  Ответ сервера:", response.text)

data = response.json()
token = data["token"]
seconds = data["seconds"]
print("  token:", token)
print("  seconds:", seconds)

response = requests.get(URL, params={"token": token})
print("Шаг 2. Проверка до готовности")
print("  Код ответа:", response.status_code)
print("  Ответ сервера:", response.text)

data = response.json()
if data["status"] == "Job is NOT ready":
    print("  Проверка status: Job is NOT ready ---> OK")
else:
    print("  Проверка status: FAIL, получили:", data.get("status"))

print("Шаг 3. Ждём", seconds, "секунд")
time.sleep(seconds)

response = requests.get(URL, params={"token": token})
print("Шаг 4. Проверка после ожидания")
print("  Код ответа:", response.status_code)
print("  Ответ сервера:", response.text)

data = response.json()
if data["status"] == "Job is ready":
    print("  Проверка status: Job is ready ---> OK")
else:
    print(f"  Проверка status: FAIL, получили: {data['status']}")

if "result" in data:
    print(f"  Проверка result: OK - {data['result']}")
else:
    print("  Проверка result: FAIL, поля нет")
