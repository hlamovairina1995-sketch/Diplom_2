from http import HTTPStatus

import allure

from data import INCORRECT_PASSWORD, INVALID_CREDENTIALS_ERROR
from user_setup import new_user_payload


@allure.feature("Логин пользователя")
@allure.title("Вход существующего пользователя")
def test_login_existing_user(api, registered_user):
    payload, _ = registered_user
    credentials = {"email": payload["email"], "password": payload["password"]}

    response = api.login(credentials)

    assert response.status_code == HTTPStatus.OK
    body = response.json()
    assert body["success"] is True
    assert body["user"] == {"email": payload["email"], "name": payload["name"]}
    assert body["accessToken"].startswith("Bearer ")
    assert body["refreshToken"]


@allure.feature("Логин пользователя")
@allure.title("Вход с неверным логином и паролем")
def test_login_with_invalid_credentials(api):
    credentials = {
        "email": new_user_payload()["email"],
        "password": INCORRECT_PASSWORD,
    }

    response = api.login(credentials)

    assert response.status_code == HTTPStatus.UNAUTHORIZED
    assert response.json() == INVALID_CREDENTIALS_ERROR
