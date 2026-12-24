
import pytest
from api_methods import ApiMethods

@pytest.fixture
def api():
    return ApiMethods()

@pytest.fixture
def courier_cleanup(api):
    # Словарь, который тест заполнит своими данными
    holder = {}
    yield holder

    # Teardown: чистим то, что создал тест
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


