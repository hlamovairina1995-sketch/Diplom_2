from http import HTTPStatus

import pytest
import requests

from api_client import StellarBurgersApi
from user_setup import new_user_payload, register_with_cleanup


@pytest.fixture
def api():
    with requests.Session() as session:
        yield StellarBurgersApi(session)


@pytest.fixture
def register_test_user(api, request):
    def register(payload):
        return register_with_cleanup(api, request.addfinalizer, payload)
    return register


@pytest.fixture
def registered_user(register_test_user):
    payload = new_user_payload()
    response = register_test_user(payload)
    response.raise_for_status()
    assert response.status_code == HTTPStatus.OK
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
