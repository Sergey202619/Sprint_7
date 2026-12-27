
from api_methods import *
from data import *
import requests
import pytest
import allure

class TestOrderList:
    @pytest.mark.parametrize('data_url',[OrderList.ACTIVE_COMPLETED_ORDER_STATION, OrderList.ACTIVE_COMPLETED_ORDER])
    @allure.title('Проверка получения списка заказов "Все активные завершенные заказы курьера" и "Все активные завершенные заказы курьера на выбранных станциях метро" ')
    def test_get_order_list_active_completed(self, api, data_url):
        courier_id = OrderList.get_courier_id(api)
        data = data_url.format(id=courier_id)
        response = api.get_orders_list(data)
        assert response.status_code == 200 and isinstance(response.json()["orders"], list)
        api.delete_courier(courier_id)

    @pytest.mark.parametrize('data_url',[OrderList.TEN_ORDER, OrderList.TEN_ORDER_STATION])
    @allure.title('Проверка получения списка заказов "10 заказов, доступных для взятия курьером" и "10 заказов, доступных для взятия курьером на выбранной станциях метро" ')
    def test_get_order_list_ten_orders(self,api, data_url):
        response = api.get_orders_list(data_url)
        assert response.status_code == 200 and isinstance(response.json()["orders"], list)
