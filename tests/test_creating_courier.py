
from api_methods import *
from data import *
import requests


class TestCourier:
    def test_creating_courier_successful(self, api, courier_cleanup):
        
        login = Courier.generate_random_string(5)
        password = Courier.generate_random_string(5)
        firstName = Courier.generate_random_string(5)
        data = {'login': login, 'password': password, 'firstName': firstName}
        courier_cleanup.update(data)
        response = api.creating_courier(data)
        
        assert response.status_code == 201 and response.json().get('ok') == True
        
    def test_cannot_create_duplicate_courier(self, api, courier_cleanup):
        login = Courier.generate_random_string(5)
        password = Courier.generate_random_string(5)
        firstName = Courier.generate_random_string(5)
        data = {'login': login, 'password': password, 'firstName': firstName}
        courier_cleanup.update(data)
        api.creating_courier(data)
        response = api.creating_courier(data)
        assert response.status_code == 409 and response.json().get('message') == "Этот логин уже используется. Попробуйте другой."

    def test_create_courier_without_login(self, api):
        login = ""
        password = Courier.generate_random_string(5)
        firstName = Courier.generate_random_string(5)
        data = {'login': login, 'password': password, 'firstName': firstName}
        response = api.creating_courier(data)
        assert response.status_code == 400 and response.json().get('message') == "Недостаточно данных для создания учетной записи"

    def test_create_courier_without_password(self, api):
        login = Courier.generate_random_string(5)
        password = ""
        firstName = Courier.generate_random_string(5)
        data = {'login': login, 'password': password, 'firstName': firstName}
        response = api.creating_courier(data)
        assert response.status_code == 400 and response.json().get('message') == "Недостаточно данных для создания учетной записи"

    def test_create_courier_without_firstName(self, api):
        login = Courier.generate_random_string(5)
        password = Courier.generate_random_string(5)
        firstName = ""
        data = {'login': login, 'password': password, 'firstName': firstName}
        response = api.creating_courier(data)
        assert response.status_code == 400 and response.json().get('message') == "Недостаточно данных для создания учетной записи"


