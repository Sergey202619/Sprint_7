
from api_methods import *
from data import *
import requests
import pytest

class TestLogin:
    def test_login_successful(self, api):
        
        response = api.login(Login.TEST_LOGIN)     
        assert response.status_code == 200 and "id" in response.json() 
    
    @pytest.mark.parametrize('login, password', Login.LACKING_DATA_LOGIN)
    def test_login_lacking_data(self, api, login, password):
        DATA = {'login': login, 'password': password}
        response = api.login(DATA)
           
        assert response.status_code == 400 and response.json().get('message') == 'Недостаточно данных для входа'

    @pytest.mark.parametrize('login, password', Login.INCORRECT_DATA_LOGIN)
    def test_login_incorrect_data(self, api, login, password):
        DATA = {'login': login, 'password': password}
        response = api.login(DATA)
        
        assert response.status_code == 404 and response.json().get('message') == 'Учетная запись не найдена'