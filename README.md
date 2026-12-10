# Stellar Burgers. Задание 2

## Создание пользователя

- `test_register_unique_user` - проверяет регистрацию нового пользователя и выдачу токенов
- `test_register_existing_user` - ожидает `403` при повторной регистрации пользователя
- `test_register_without_required_field` - ожидает `403` при отсутствии `email`, `password` или `name` по отдельности

## Логин пользователя

- `test_login_existing_user` - проверяет вход зарегистрированного пользователя и выдачу токенов
- `test_login_with_invalid_credentials` - ожидает `401` при входе с незарегистрированным email и неверным паролем

## Создание заказа

- `test_create_order_with_authorization` - проверяет создание заказа с токеном, номер заказа и email владельца
- `test_create_order_without_authorization` - ожидает `401` при оформлении заказа без токена
- `test_create_order_with_ingredients` - проверяет состав заказа и суммарную стоимость ингредиентов
- `test_create_order_without_ingredients` - ожидает `400` при пустом списке ингредиентов
- `test_create_order_with_malformed_ingredient_hash` - ожидает `500` при хеше неверного формата
- `test_create_order_with_unknown_ingredient_id` - ожидает `400` при хеше корректного формата, которого нет в каталоге
