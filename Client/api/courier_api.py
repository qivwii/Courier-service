import requests
from config import API_URL

class CourierAPI:
    @staticmethod
    def login(login, password):
        data = {
            "login": login,
            "password": password
        }
        try:
            responce = requests.post(f"{API_URL}/login", json = data, timeout = 5)
            responce.raise_for_status()
            return responce.json()
        except requests.exceptions.ConnectionError:
            return {
                "success": False,
                "message": "Не удалось подключиться к серверу"
            }
        except requests.exceptions.HTTPError:
            return {
                "success": False,
                "message": "Неверный логин или пароль"
            }
