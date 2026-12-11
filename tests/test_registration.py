from http import HTTPStatus

import allure
import pytest

from data import (
    DUPLICATE_USER_ERROR,
    MISSING_REGISTRATION_FIELD_ERROR,
    REQUIRED_REGISTRATION_FIELDS,
)
from user_setup import new_user_payload


@allure.feature("Создание пользователя")
class TestRegistration:
    @allure.title("Регистрация уникального пользователя")
    @allure.step("Зарегистрировать пользователя и проверить данные и токены")
    def test_register_unique_user(self, register_test_user):
        payload = new_user_payload()

        response = register_test_user(payload)

        assert response.status_code == HTTPStatus.OK
        body = response.json()
        assert body["success"] is True
        assert body["user"] == {"email": payload["email"], "name": payload["name"]}
        assert body["accessToken"].startswith("Bearer ")
        assert body["refreshToken"]

    @allure.title("Повторная регистрация существующего пользователя")
    @allure.step("Повторно отправить данные пользователя и проверить отказ")
    def test_register_existing_user(self, api, registered_user):
        payload, _ = registered_user

        response = api.register(payload)

        assert response.status_code == HTTPStatus.FORBIDDEN
        assert response.json() == DUPLICATE_USER_ERROR

    @allure.title("Регистрация без обязательного поля {missing_field}")
    @pytest.mark.parametrize("missing_field", REQUIRED_REGISTRATION_FIELDS)
    @allure.step("Отправить запрос без поля {missing_field} и проверить ошибку")
    def test_register_without_required_field(self, register_test_user, missing_field):
        payload = new_user_payload()
        del payload[missing_field]

        response = register_test_user(payload)

        assert response.status_code == HTTPStatus.FORBIDDEN
        assert response.json() == MISSING_REGISTRATION_FIELD_ERROR
