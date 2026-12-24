
import requests

from curl import *

class ApiMethods:
    def login(self, payload):
        return requests.post(f"{BASE_URL}/api/v1/courier/login", json=payload )

    def creating_courier(self, payload):
        return requests.post(f"{BASE_URL}/api/v1/courier", json=payload )

    def delete_courier(self, id):
        return requests.delete(f"{BASE_URL}/api/v1/courier/{id}")