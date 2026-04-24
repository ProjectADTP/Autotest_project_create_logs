import requests

from utils.logger import Logger


class RequestMethods:
    # Заголовок с указанием json расширения
    headers = {'Content-Type': 'application/json'}
    # Куки
    cookie = None

    # Get-запрос с указанием адреса,
    # заголовка, куков, возвращающий ответ и записывающий логи
    @staticmethod
    def get(url):
        Logger.add_request_to_file(url, method='GET')
        response = requests.get(url, headers=RequestMethods.headers, cookies=RequestMethods.cookie)
        Logger.add_response(response)
        return response

    # Post-запрос с указанием адреса, тела в формате json,
    # заголовка, куков, возвращающий ответ и записывающий логи
    @staticmethod
    def post(url, body):
        Logger.add_request_to_file(url, method='POST')
        response = requests.post(url, json=body, headers=RequestMethods.headers, cookies=RequestMethods.cookie)
        Logger.add_response(response)
        return response

    # Put-запрос с указанием адреса, тела в формате json,
    # заголовка, куков, возвращающий ответ и записывающий логи
    @staticmethod
    def put(url, body):
        Logger.add_request_to_file(url, method='PUT')
        response = requests.put(url, json=body, headers=RequestMethods.headers, cookies=RequestMethods.cookie)
        Logger.add_response(response)
        return response

    # Delete-запрос с указанием адреса, тела в формате json,
    # заголовка, куков, возвращающий ответ и записывающий логи
    @staticmethod
    def delete(url, body):
        Logger.add_request_to_file(url, method='DELETE')
        response = requests.delete(url, json=body, headers=RequestMethods.headers, cookies=RequestMethods.cookie)
        Logger.add_response(response)
        return response
