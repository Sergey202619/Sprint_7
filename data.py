
import allure
import random
import string

class Login:
    
    LACKING_DATA_LOGIN = [
    ('','1234'),
    ('Goga','')
    ]

    INCORRECT_DATA_LOGIN = {
    "login": "djfhfhw",
    "password": "rrjrij"
    }

class Courier:
    @allure.step('Генерация логина пароля')
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

class Order:

    TEST_DATA_ORDER = [
        ("Naruto", "Uchiha", "Konoha, 142 apt.", 4, "+7 800 355 35 35", 5, "2020-06-06", "Saske, come back to Konoha", ["BLACK"]),
        ("Naruto", "Uchiha", "Konoha, 142 apt.", 4, "+7 800 355 35 35", 5, "2020-06-06", "Saske, come back to Konoha", ["GRAY"]),
        ("Naruto", "Uchiha", "Konoha, 142 apt.", 4, "+7 800 355 35 35", 5, "2020-06-06", "Saske, come back to Konoha", ["BLACK","GREY"]),
        ("Naruto", "Uchiha", "Konoha, 142 apt.", 4, "+7 800 355 35 35", 5, "2020-06-06", "Saske, come back to Konoha", [])
    ]

class OrderList:

    ACTIVE_COMPLETED_ORDER = 'orders?courierId={id}'
    ACTIVE_COMPLETED_ORDER_STATION = 'orders?courierId={id}&nearestStation=["1", "2"]'
    TEN_ORDER = 'orders?limit=10&page=0'
    TEN_ORDER_STATION = 'orders?limit=10&page=0&nearestStation=["110"]'

    @allure.step('Получение id зарегестрированного курьера')
    def get_courier_id(api):
        login = Courier.generate_random_string(5)
        password = Courier.generate_random_string(5)
        firstName = Courier.generate_random_string(5)
        data_registration = {'login': login, 'password': password, 'firstName': firstName}
        response_registration = api.creating_courier(data_registration)
        if response_registration.status_code != 201:
            raise Exception(f"Ошибка регистрации: {response_registration.status_code}")
        data_login = {'login': login, 'password': password}
        response_login = api.login(data_login)
        if response_login.status_code != 200:
            raise Exception(f"Ошибка авторизации: {response_login.status_code}")
        courier_id = response_login.json()["id"]
        return courier_id


        