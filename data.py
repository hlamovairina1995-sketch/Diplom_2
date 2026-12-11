REQUIRED_REGISTRATION_FIELDS = ("email", "password", "name")
INCORRECT_PASSWORD = "Wrong-test-password!"
MALFORMED_INGREDIENT_HASH = "invalid-ingredient-hash"
UNKNOWN_INGREDIENT_ID = "000000000000000000000000"

DUPLICATE_USER_ERROR = {"success": False, "message": "User already exists"}
MISSING_REGISTRATION_FIELD_ERROR = {
    "success": False,
    "message": "Email, password and name are required fields",
}
INVALID_CREDENTIALS_ERROR = {
    "success": False,
    "message": "email or password are incorrect",
}
MISSING_INGREDIENTS_ERROR = {
    "success": False,
    "message": "Ingredient ids must be provided",
}

UNKNOWN_INGREDIENT_ERROR = {
    "success": False,
    "message": "One or more ids provided are incorrect",
}
