
import pytest
from api_methods import ApiMethods
from data import *

@pytest.fixture
def api():
    return ApiMethods()

@pytest.fixture
def courier_cleanup(api):
    holder = {}
    yield holder
    try:
        if "login" in holder:
            resp = api.login({
                "login": holder["login"],
                "password": holder["password"],
            })
            courier_id = resp.json().get("id")
            
            if courier_id is not None:
                api.delete_courier(courier_id)
                
    except Exception:
        pass

@pytest.fixture
def courier_registration(api):
    login = Courier.generate_random_string(5)
    password = Courier.generate_random_string(5)
    firstName = Courier.generate_random_string(5)
    data = {'login': login, 'password': password, 'firstName': firstName}
    response = api.creating_courier(data)
    if response.status_code != 201:
        raise Exception(f"Ошибка регистрации: {response.status_code}")
    
    return {'login': login, 'password': password}
