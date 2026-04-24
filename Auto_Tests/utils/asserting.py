import json


class Asserts:
    # Метод проверки полученного статус кода с ожидаемым
    @staticmethod
    def assert_status_code(response_status_code, status_code):
        assert status_code == response_status_code, \
            f'Ошибка! Ожидался статус код: {status_code}, получено: {response_status_code}'
        print('Успешно! Статус-код корректен')

    # Метод проверки наличия обязательных полей в json ответе
    @staticmethod
    def assert_response_data(response, expected_data):
        assert list(json.loads(response)) == expected_data, \
            f'Ошибка! Ожидался набор данных: {expected_data}, получено: {list(json.loads(response))}'
        print('Успешно! Необходимые поля присутствуют')

    # Метод проверки содержимого json ответа
    @staticmethod
    def assert_response_value(response, field, expected_value):
        current_value = response.json().get(field)
        assert expected_value in current_value, \
            (f'Ошибка! Ожидось значение в поле \'{field}\': '
             f'{expected_value}, получено: {current_value}')
        print('Успешно! Значения полей корректны!')
