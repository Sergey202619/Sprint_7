
from api_methods import *
from data import *
import requests
import pytest
import allure

class TestOrder:

    @pytest.mark.parametrize('firstName, lastName, address, metroStation, phone, rentTime, deliveryDate, comment, color', Order.TEST_DATA_ORDER)
    @allure.title('Проверка удачного создания заказа с выбором цвета "black", цвета "gray", обоих цветов, без выбора цвета')
    def test_creating_order_successful(self, api, firstName, lastName, address, metroStation, phone, rentTime, deliveryDate, comment, color):
        data = {
            'firstName': firstName,
            'lastName': lastName,
            'address': address,
            'metroStation': metroStation,
            'phone': phone,
            'rentTime': rentTime,
            'deliveryDate': deliveryDate,
            'comment': comment,
            'color': color
        }
        response = api.creating_order(data)
        assert response.status_code == 201 and "track" in response.json()

        