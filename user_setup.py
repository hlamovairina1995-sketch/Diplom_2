from functools import partial
from http import HTTPStatus
from uuid import uuid4


def new_user_payload():
    unique_id = uuid4().hex
    return {
        "email": f"stellar-api-{unique_id}@example.com",
        "password": f"Test-{uuid4().hex}!",
        "name": f"API Test {unique_id[:8]}",
    }


def _delete_user(api, headers):
    response = api.delete_user(headers)
    response.raise_for_status()
    assert response.json()["success"] is True


def register_with_cleanup(api, add_cleanup, payload):
    response = api.register(payload)
    if response.status_code == HTTPStatus.OK:
        headers = {"Authorization": response.json()["accessToken"]}
        add_cleanup(partial(_delete_user, api, headers))
    return response
