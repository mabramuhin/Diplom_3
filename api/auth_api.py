import requests
from config.urls import REGISTER_API_URL, USER_API_URL, LOGIN_API_URL


class AuthAPI:
    @staticmethod
    def register_user(data: dict):
        return requests.post(REGISTER_API_URL, json=data)

    @staticmethod
    def login(data: dict):
        return requests.post(LOGIN_API_URL, json=data)

    @staticmethod
    def delete_user(headers: dict):
        return requests.delete(USER_API_URL, headers=headers)
