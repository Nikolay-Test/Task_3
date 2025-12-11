import allure
import urls
from helpers import fake_data
from locators.login_page import LoginPageLocators
from pages.login_page import LoginPage
from pages.main_page import MainPage

@allure.feature('Восстановление пароля')
class TestPasswordRecovery:

    @allure.title('Проверка перехода на страницу восстановления пароля')
    def test_go_to_the_password_recovery_page(self, driver):

        main = MainPage(driver)
        main.load_page(urls.BASE_URL)
        main.click_on_personal_account_button()

        login = LoginPage(driver)
        login.click_on_recovery_password_button()

        assert login.get_url() == urls.FORGOT_PASSWORD_URL

    @allure.title('Проверка ввода почты и клика по кнопке "Восстановить"')
    def test_enter_email_and_password_reset_page_redirection(self, driver):

        name, email, password = fake_data()

        main = MainPage(driver)
        main.load_page(urls.BASE_URL)
        main.click_on_personal_account_button()

        login = LoginPage(driver)
        login.click_on_recovery_password_button()
        login.set_email_on_recovery_password_page(email)
        login.click_on_recovery_button()
        login.waiting_for_password_recovery_page()

        assert login.get_url() == urls.RESET_PASSWORD_URL

    @allure.title('Проверка активности поля пароля при клике на глазик')
    def test_password_visibility_toggle_works(self, driver):

        name, email, password = fake_data()

        main = MainPage(driver)
        main.load_page(urls.BASE_URL)
        main.click_on_personal_account_button()

        login = LoginPage(driver)
        login.click_on_recovery_password_button()
        login.set_email_on_recovery_password_page(email)
        login.click_on_recovery_button()
        login.set_password_on_recovery_password_page(password)
        login.click_on_hide_password_button()
        value = login.get_hide_password_element_value()

        assert LoginPageLocators.ACTIVE_PASSWORD_FIELD_CLASS in value
        