import allure
import urls
from faker import Faker
from random import randint
import requests


fake = Faker('ru_RU')


@allure.step("Сгенерировать фейковые данные пользователя")
def fake_data():
    email = fake.email()
    password = fake.password(length=randint(6, 15), special_chars=False)
    name = fake.name()
    return email, password, name

class AuthMethods:

    @staticmethod
    @allure.step("Получить токен авторизации")
    def get_tokens(user_data):
        response = requests.post(f'{urls.LOGIN}', 
                              json={'email': user_data['email'], 
                                   'password': user_data['password']}, 
                              timeout=10, verify=False)
        response.raise_for_status()
        return response.json().get('accessToken')
    
class UserMethods:

    @staticmethod
    @allure.step("Зарегистрировать пользователя")
    def registration_user(body):
        return requests.post(urls.REGISTRY, json=body, timeout=10, verify=False)

    @staticmethod
    @allure.step("Удалить пользователя")
    def delete_user(token):
        return requests.delete(urls.DELETE, headers={'Authorization': token}, timeout=10, verify=False)
    