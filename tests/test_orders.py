from http import HTTPStatus

import allure

from data import (
    MALFORMED_INGREDIENT_HASH,
    MISSING_INGREDIENTS_ERROR,
    UNKNOWN_INGREDIENT_ERROR,
    UNKNOWN_INGREDIENT_ID,
)


@allure.feature("Создание заказа")
@allure.title("Оформление заказа с авторизацией")
def test_create_order_with_authorization(
    api, registered_user, auth_headers, order_ingredients
):
    payload, _ = registered_user
    bun, filling = order_ingredients

    response = api.create_order([bun["_id"], filling["_id"]], headers=auth_headers)

    assert response.status_code == HTTPStatus.OK
    body = response.json()
    assert body["success"] is True
    assert body["order"]["number"] > 0
    assert body["order"]["owner"]["email"] == payload["email"]


@allure.feature("Создание заказа")
@allure.title("Сервер отклоняет заказ без авторизации")
def test_create_order_without_authorization(api, order_ingredients):
    bun, filling = order_ingredients

    response = api.create_order([bun["_id"], filling["_id"]])

    assert response.status_code == HTTPStatus.UNAUTHORIZED, (
        f"Ожидался отказ без токена. HTTP {response.status_code}, "
        f"ответ API: {response.text}"
    )
    assert response.json()["success"] is False


@allure.feature("Создание заказа")
@allure.title("Заказ содержит переданные ингредиенты и их суммарную стоимость")
def test_create_order_with_ingredients(api, auth_headers, order_ingredients):
    bun, filling = order_ingredients
    ingredient_ids = [bun["_id"], filling["_id"]]

    response = api.create_order(ingredient_ids, headers=auth_headers)

    assert response.status_code == HTTPStatus.OK
    body = response.json()
    assert body["success"] is True
    order = body["order"]
    actual_ingredient_ids = [ingredient["_id"] for ingredient in order["ingredients"]]
    assert sorted(actual_ingredient_ids) == sorted(ingredient_ids)
    assert order["price"] == bun["price"] + filling["price"]


@allure.feature("Создание заказа")
@allure.title("Сервер отклоняет заказ с пустым списком ингредиентов")
def test_create_order_without_ingredients(api):
    response = api.create_order([])

    assert response.status_code == HTTPStatus.BAD_REQUEST
    assert response.json() == MISSING_INGREDIENTS_ERROR


@allure.feature("Создание заказа")
@allure.title("Сервер возвращает HTTP 500 для хеша неверного формата")
def test_create_order_with_malformed_ingredient_hash(api):
    response = api.create_order([MALFORMED_INGREDIENT_HASH])

    assert response.status_code == HTTPStatus.INTERNAL_SERVER_ERROR


@allure.feature("Создание заказа")
@allure.title("Сервер отклоняет хеш корректного формата, которого нет в каталоге")
def test_create_order_with_unknown_ingredient_id(api):
    response = api.create_order([UNKNOWN_INGREDIENT_ID])

    assert response.status_code == HTTPStatus.BAD_REQUEST
    assert response.json() == UNKNOWN_INGREDIENT_ERROR
