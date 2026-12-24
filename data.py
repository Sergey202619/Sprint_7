
import requests
import random
import string

class Login:
    TEST_LOGIN = {
    "login": "Goga",
    "password": "1234"
    }

    LACKING_DATA_LOGIN = [
    ('','1234'),
    ('Goga','')
    ]

    INCORRECT_DATA_LOGIN = [
    ('Go','1234'),
    ('Goga','1234rty'),
    ('orkfd', '56789')
]

class Courier:

    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    #def clean_courier(self,api, payload):
     #  
      #  response = api.login(payload)
       # id = response.json().get("id")
        #data_id = {"id": id}
        #response = api.delete_courier(data_id)
        #print(response.status_code)
