
from api_methods import *
from data import *
import requests
import pytest
import allure

class TestLogin:
    @allure.title('Проверка удачного логина при корректном вводе "login", "password" зарегестрированного курьера')
    def test_login_successful(self, api, courier_registration):
        test_login = {
            'login': courier_registration['login'],
            'password': courier_registration['password']
        }
        response = api.login(test_login)     
        assert response.status_code == 200 and "id" in response.json() 
        api.delete_courier(response.json().get("id"))
    
    @pytest.mark.parametrize('login, password', Login.LACKING_DATA_LOGIN)
    @allure.title('Проверка некорректного логина при незаполненом поле "login" и заполненом поле "password", при заполненом поле "login" и незаполненом поле "password" зарегестрированного курьера')
    def test_login_lacking_data(self, api, login, password):
        data = {'login': login, 'password': password}
        response = api.login(data)
           
        assert response.status_code == 400 and response.json().get('message') == 'Недостаточно данных для входа'

    @allure.title('Проверка некорректного логина не зарегестрированного курьера')
    def test_login_incorrect_data(self, api):
        
        response = api.login(Login.INCORRECT_DATA_LOGIN)
        
        assert response.status_code == 404 and response.json().get('message') == 'Учетная запись не найдена'

    @allure.title('Проверка некорректного логина при заполнение некорректным значением поля "login" и заполнением корректным значением поля "password" зарегестрированного курьера')
    def test_login_incorrect_data_login(self, api, courier_registration, courier_cleanup):

        origin_login = courier_registration['login']
        origin_password = courier_registration['password']
        data_incorrect = {
            'login': origin_login[1:],
            'password': origin_password
        }
        data = {
            'login': origin_login,
            'password': origin_password
        }
        courier_cleanup.update(data)
        response = api.login(data_incorrect)
        assert response.status_code == 404 and response.json().get('message') == 'Учетная запись не найдена'

    @allure.title('Проверка некорректного логина при заполнение корректным значением поля "login" и некорректным значением заполненого поля "password" зарегестрированного курьера')
    def test_login_incorrect_data_password(self, api, courier_registration, courier_cleanup):

        origin_login = courier_registration['login']
        origin_password = courier_registration['password']
        data_incorrect = {
            'login': origin_login,
            'password': origin_password[1:]
        }
        data = {
            'login': origin_login,
            'password': origin_password
        }
        courier_cleanup.update(data)
        response = api.login(data_incorrect)
        assert response.status_code == 404 and response.json().get('message') == 'Учетная запись не найдена'



