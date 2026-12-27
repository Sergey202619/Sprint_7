
import requests
import allure
from curl import *

class ApiMethods:
    @allure.step('Отпавляем запрос на логин курьера в системе')
    def login(self, payload):
        return requests.post(f"{BASE_URL}/api/v1/courier/login", json=payload )

    @allure.step('Отпавляем запрос на регистрацию курьера')
    def creating_courier(self, payload):
        return requests.post(f"{BASE_URL}/api/v1/courier", json=payload )

    @allure.step('Отпавляем запрос на удаление зарегестрированного курьера')
    def delete_courier(self, id):
        return requests.delete(f"{BASE_URL}/api/v1/courier/{id}")

    @allure.step('Отпавляем запрос на создание заказа')
    def creating_order(self, payload):
        return requests.post(f"{BASE_URL}/api/v1/orders", json=payload)

    @allure.step('Отпавляем запрос на получение списка закозов')
    def get_orders_list(self, pen):
        return requests.get(f"{BASE_URL}/api/v1/{pen}")