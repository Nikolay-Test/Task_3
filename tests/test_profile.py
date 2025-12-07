import allure
import urls
from pages.login_page import LoginPage
from pages.main_page import MainPage
from pages.profile_page import ProfilePage

@allure.feature('Аккауннт')
class TestProfile:

    @allure.title('Проверка перехода по клику на "Личный кабинет"')
    def test_navigate_to_personal_account_after_login(self, driver, authorized_user):

        main = authorized_user

        main.click_on_personal_account_button()

        personal = ProfilePage(driver)
        personal.wait_for_load_page()

        assert personal.get_url() == urls.PERSONAL_ACCOUNT_URL

    @allure.title('Проверка перехода в раздел "История заказов"')
    def test_go_to_the_order_history_from_personal_account(self, driver, authorized_user):

        main = authorized_user
        main.click_on_personal_account_button()

        personal = ProfilePage(driver)
        personal.click_on_order_history_button()

        assert personal.get_url() == urls.ORDER_HISTORY_URL

    @allure.title('Проверка выхода из аккаунта')
    def test_logout_from_personal_account(self, driver, authorized_user):

        main = authorized_user
        main.click_on_personal_account_button()

        personal = ProfilePage(driver)
        personal.click_on_logout_button()

        login = LoginPage(driver)
        login.wait_for_load_login_page()

        assert login.get_url() == urls.LOGIN_URL
        