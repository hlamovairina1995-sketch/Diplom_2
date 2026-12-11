from http import HTTPStatus

import allure

from data import INCORRECT_PASSWORD, INVALID_CREDENTIALS_ERROR
from user_setup import new_user_payload


@allure.feature("Логин пользователя")
class TestLogin:
    @allure.title("Вход существующего пользователя")
    @allure.step("Войти и проверить данные пользователя и токены")
    def test_login_existing_user(self, api, registered_user):
        payload, _ = registered_user
        credentials = {"email": payload["email"], "password": payload["password"]}

        response = api.login(credentials)

        assert response.status_code == HTTPStatus.OK
        body = response.json()
        assert body["success"] is True
        assert body["user"] == {"email": payload["email"], "name": payload["name"]}
        assert body["accessToken"].startswith("Bearer ")
        assert body["refreshToken"]

    @allure.title("Вход с неверным логином и паролем")
    @allure.step("Отправить неверные данные для входа и проверить отказ")
    def test_login_with_invalid_credentials(self, api):
        credentials = {
            "email": new_user_payload()["email"],
            "password": INCORRECT_PASSWORD,
        }

        response = api.login(credentials)

        assert response.status_code == HTTPStatus.UNAUTHORIZED
        assert response.json() == INVALID_CREDENTIALS_ERROR
