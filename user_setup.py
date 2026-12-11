from uuid import uuid4


def new_user_payload():
    unique_id = uuid4().hex
    return {
        "email": f"stellar-api-{unique_id}@example.com",
        "password": f"Test-{uuid4().hex}!",
        "name": f"API Test {unique_id[:8]}",
    }
