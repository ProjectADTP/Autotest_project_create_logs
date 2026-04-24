from requests import Response
from utils.asserting import Asserts
from utils.api import GoogleMapsApi


# Класс с тестами
class TestCreatePlace:
    # Тест создания нового места
    def test_create_new_place(self):
        # Объект класса Google Maps API
        gmapi = GoogleMapsApi()
        # Объект класса Asserts
        assertion = Asserts()

        # Вызов метода создания нового места
        print("\nМетод POST")
        result_post: Response = gmapi.create_new_place()

        # Проверка статус кода
        assertion.assert_status_code(result_post.status_code, 200)
        # Проверка наличия обязательных полей
        assertion.assert_response_data(
            result_post.text,
            ['status', 'place_id', 'scope', 'reference', 'id']
        )
        # Проверка значений полей
        assertion.assert_response_value(
            result_post,
            'status',
            'OK'
        )

        # Вызов метода получения данных о месте по place_id
        print("\nМетод Get после Post")
        result_get: Response = gmapi.get_place_by_place_id(result_post.json()["place_id"])

        # Проверка статус кода
        assertion.assert_status_code(result_get.status_code, 200)
        # Проверка наличия обязательных полей
        assertion.assert_response_data(
            result_get.text,
            ['location', 'accuracy', 'name',
             'phone_number', 'address', 'types', 'website', 'language']
        )
        # Проверка значений полей
        assertion.assert_response_value(
            result_get,
            'address',
            '29, side layout, cohen 09'
        )

        # Вызов метода обновления данных о месте по place_id
        print("\nМетод Put")
        result_put: Response = gmapi.update_place_by_place_id(result_post.json()["place_id"])

        # Проверка статус кода
        assertion.assert_status_code(result_put.status_code, 200)
        # Проверка наличия обязательных полей
        assertion.assert_response_data(
            result_put.text,
            ['msg']
        )
        # Проверка значений полей
        assertion.assert_response_value(
            result_put,
            'msg',
            'Address successfully updated'
        )

        # Вызов метода получения данных о месте по place_id
        print("\nМетод Get после Put")
        result_get: Response = gmapi.get_place_by_place_id(result_post.json()["place_id"])

        # Проверка статус кода
        assertion.assert_status_code(result_get.status_code, 200)
        # Проверка наличия обязательных полей
        assertion.assert_response_data(
            result_get.text,
            ['location', 'accuracy', 'name',
             'phone_number', 'address', 'types', 'website', 'language']
        )
        # Проверка значений полей
        assertion.assert_response_value(
            result_get,
            'address',
            '100 Lenina street, RU'
        )

        # Вызов метода обновления данных о месте по place_id
        print("\nМетод Delete")
        result_delete: Response = gmapi.delete_place_by_place_id(result_post.json()["place_id"])

        # Проверка статус кода
        assertion.assert_status_code(result_delete.status_code, 200)
        # Проверка наличия обязательных полей
        assertion.assert_response_data(
            result_delete.text,
            ['status']
        )
        # Проверка значений полей
        assertion.assert_response_value(
            result_delete,
            'status',
            'OK'
        )

        # Вызов метода получения данных о месте по place_id
        print("\nМетод Get после Delete")
        result_get: Response = gmapi.get_place_by_place_id(result_post.json()["place_id"])

        # Проверка статус кода
        assertion.assert_status_code(result_get.status_code, 404)
        # Проверка наличия обязательных полей
        assertion.assert_response_data(
            result_get.text,
            ['msg']
        )
        # Проверка значений полей
        assertion.assert_response_value(
            result_get,
            'msg',
            'failed'
        )
