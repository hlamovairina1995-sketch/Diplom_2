from os import getenv


BASE_URL = getenv(
    "STELLAR_BURGERS_BASE_URL", "https://stellarburgers.education-services.ru"
).rstrip("/")
REQUEST_TIMEOUT = 15

REGISTER_PATH = "/api/auth/register"
LOGIN_PATH = "/api/auth/login"
USER_PATH = "/api/auth/user"
INGREDIENTS_PATH = "/api/ingredients"
ORDERS_PATH = "/api/orders"
