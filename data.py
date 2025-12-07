from helpers import fake_data


class Data:

    @staticmethod
    def user_body():
        email, password, name = fake_data()
        return {
            'email': email,
            'password': password,
            'name': name
        }

class Ingredients:
    INGREDIENT = [
        '61c0c5a71d1f82001bdaaa6d',
        '61c0c5a71d1f82001bdaaa72',
        '61c0c5a71d1f82001bdaaa6e'
    ]

TIMEOUT = 25
