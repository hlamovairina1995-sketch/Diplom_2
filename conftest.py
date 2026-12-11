from http import HTTPStatus

import pytest
import requests

from api_client import StellarBurgersApi
from user_setup import new_user_payload


@pytest.fixture
def api():
    with requests.Session() as session:
        yield StellarBurgersApi(session)


@pytest.fixture
def _delete_user(api):
    users_to_delete = []
    yield users_to_delete

    for headers in users_to_delete:
        response = api.delete_user(headers)
        response.raise_for_status()
        if response.json()["success"] is not True:
            raise RuntimeError("Не удалось удалить тестового пользователя")


@pytest.fixture
def register_test_user(api, _delete_user):
    def register(payload):
        response = api.register(payload)
        if response.status_code == HTTPStatus.OK:
            _delete_user.append({"Authorization": response.json()["accessToken"]})
        return response

    return register


@pytest.fixture
def registered_user(register_test_user):
    payload = new_user_payload()
    response = register_test_user(payload)
    response.raise_for_status()
    return payload, response.json()


@pytest.fixture
def auth_headers(registered_user):
    _, user = registered_user
    return {"Authorization": user["accessToken"]}


@pytest.fixture
def order_ingredients(api):
    response = api.list_ingredients()
    response.raise_for_status()
    ingredients = response.json()["data"]
    buns = [ingredient for ingredient in ingredients if ingredient["type"] == "bun"]
    fillings = [ingredient for ingredient in ingredients if ingredient["type"] == "main"]
    return buns[0], fillings[0]
