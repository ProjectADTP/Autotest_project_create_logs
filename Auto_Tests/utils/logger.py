import datetime
import os


class Logger:
    # Имя файла логов
    file_name = f'logs/log_{datetime.datetime.now().strftime("%Y%m%d-%H%M%S")}.log'

    # Метод записи данных в файл
    @classmethod
    def write_log_to_file(cls, data):
        with open(cls.file_name, 'a', encoding='utf-8') as logger_file:
            logger_file.write(data)

    # Добавление данных в файл логов о запросе
    @classmethod
    def add_request_to_file(cls, url, method):
        data_to_log = f'\n-----\n'
        data_to_log += f'Test:{os.environ.get('PYTEST_CURRENT_TEST')}\n'
        data_to_log += f'Time:{str(datetime.datetime.now())}\n'
        data_to_log += f'Request method:{method}\n'
        data_to_log += f'Request url:{url}\n'

        cls.write_log_to_file(data_to_log)

    # Добавление данных в файл логов об ответе
    @classmethod
    def add_response(cls, result):
        headers_as_dict = dict(result.headers)
        cookies_as_dict = dict(result.cookies)

        data_to_log = f'Response code:{result.status_code}\n'
        data_to_log += f'Response text:{result.text}\n'
        data_to_log += f'Response headers:{headers_as_dict}\n'
        data_to_log += f'Response cookies:{cookies_as_dict}\n'
        data_to_log += f'\n-----\n'

        cls.write_log_to_file(data_to_log)
