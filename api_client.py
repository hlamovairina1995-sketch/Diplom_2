import allure

from settings import (
    BASE_URL,
    INGREDIENTS_PATH,
    LOGIN_PATH,
    ORDERS_PATH,
    REGISTER_PATH,
    REQUEST_TIMEOUT,
    USER_PATH,
)


class StellarBurgersApi:
    def __init__(self, session):
        self.session = session

    def register(self, payload):
        with allure.step(f"Отправить POST {REGISTER_PATH}"):
            return self.session.post(
                BASE_URL + REGISTER_PATH, json=payload, timeout=REQUEST_TIMEOUT
            )

    def login(self, payload):
        with allure.step(f"Отправить POST {LOGIN_PATH}"):
            return self.session.post(
                BASE_URL + LOGIN_PATH, json=payload, timeout=REQUEST_TIMEOUT
            )

    def delete_user(self, headers):
        with allure.step("Удалить созданного тестового пользователя"):
            return self.session.delete(
                BASE_URL + USER_PATH, headers=headers, timeout=REQUEST_TIMEOUT
            )

    def list_ingredients(self):
        with allure.step("Получить список доступных ингредиентов"):
            return self.session.get(BASE_URL + INGREDIENTS_PATH, timeout=REQUEST_TIMEOUT)

    def create_order(self, ingredient_ids, headers=None):
        with allure.step(f"Отправить POST {ORDERS_PATH}"):
            return self.session.post(
                BASE_URL + ORDERS_PATH,
                json={"ingredients": ingredient_ids},
                headers=headers,
                timeout=REQUEST_TIMEOUT,
            )
