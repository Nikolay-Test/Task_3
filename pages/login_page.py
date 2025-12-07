import allure
from locators.login_page import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):

    @allure.step('Ввести данные в поля "Email": {email} и "Пароль": {password}. Кликнуть по кнопке "Войти"')
    def authorization(self, email, password):
        self.send_keys_to_input(LoginPageLocators.EMAIL_INPUT, email)
        self.send_keys_to_input(LoginPageLocators.PASSWORD_INPUT, password)
        self.click_on_element(LoginPageLocators.LOGIN_BUTTON)

    @allure.step('Кликнуть по кнопке Восстановить пароль')
    def click_on_recovery_password_button(self):
        self.click_on_element(LoginPageLocators.PASSWORD_RECOVERY_LINK)

    @allure.step('Ввести данные в поле "Email" страницы Восстановление пароля: {keys}')
    def set_email_on_recovery_password_page(self, keys):
        self.send_keys_to_input(LoginPageLocators.RECOVERY_EMAIL_INPUT, keys)

    @allure.step('Кликнуть по кнопке Восстановить')
    def click_on_recovery_button(self):
        self.click_on_element(LoginPageLocators.RECOVERY_BUTTON)

    @allure.step('Ожидание страницы восстановления пароля')
    def waiting_for_password_recovery_page(self):
        self.wait_for_element(LoginPageLocators.RECOVERY_PASSWORD_INPUT)

    @allure.step('Ввести данные в поле "Пароль" страницы Восстановление пароля: {keys}')
    def set_password_on_recovery_password_page(self, keys):
        self.send_keys_to_input(LoginPageLocators.RECOVERY_PASSWORD_INPUT, keys)

    @allure.step('Кликнуть по иконке скрыть/показать пароль')
    def click_on_hide_password_button(self):
        self.click_on_element(LoginPageLocators.PASSWORD_VISIBILITY_TOGGLE)

    @allure.step('Получить состояние поля "Пароль"')
    def get_hide_password_element_value(self):
        return self.get_element_value(LoginPageLocators.PASSWORD_FIELD_CONTAINER, 'class')

    @allure.step('Получить состояние поля "Пароль"')
    def wait_for_load_login_page(self):
        self.wait_for_element(LoginPageLocators.EMAIL_INPUT)
        