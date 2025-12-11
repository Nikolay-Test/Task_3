import allure
from data import *
import urls
from locators.main_page import MainPageLocators
from pages.main_page import MainPage

@allure.feature('Основная функциональность')
class TestMainFunctions:

    @allure.title('Переход по клику на "Конструктор"')
    def test_click_on_constructor_button(self, driver):

        main = MainPage(driver)
        main.load_page(urls.LOGIN_URL)
        main.click_on_constructor()

        assert main.get_url() == urls.BASE_URL

    @allure.title('Переход по клику на "Лента Заказов"')
    def test_click_on_feed_button(self, driver):

        main = MainPage(driver)
        main.load_page(urls.BASE_URL)
        main.click_on_feed()

        assert main.get_url() == urls.FEED_URL

    @allure.title('Появление всплывающего окна с деталями при клике на ингредиент')
    def test_ingredient_details_modal_opens_on_click(self, driver):

        main = MainPage(driver)

        main.load_page(urls.BASE_URL)
        main.click_on_ingredient(Ingredients.INGREDIENT[0])
        value = main.check_window()

        assert value == MainPageLocators.OPENED_MODAL_CLASS

    @allure.title('Закрытие всплывающего окна при клике на крестик')
    def test_close_ingredient_details_modal(self, driver):

        main = MainPage(driver)

        main.load_page(urls.BASE_URL)
        main.click_on_ingredient(Ingredients.INGREDIENT[0])
        main.close_window()

        assert main.window_invisibility() is True

    @allure.title('Увеличение каунтера ингредиента при его добавлении')
    def test_ingredient_counter_after_adding_to_order(self, driver):

        main = MainPage(driver)

        main.load_page(urls.BASE_URL)
        main.add_ingredient(Ingredients.INGREDIENT[0])
        value = main.get_count_ingredient(Ingredients.INGREDIENT[0])

        assert value == '2'

    @allure.title('Оформление заказа авторизованным пользователем')
    def test_order_with_login_user(self, authorized_user):

        main = authorized_user

        main.add_ingredient(Ingredients.INGREDIENT[0])
        main.add_ingredient(Ingredients.INGREDIENT[1])
        main.add_ingredient(Ingredients.INGREDIENT[2])
        main.click_on_order_button()
        value = main.check_window()

        assert value == MainPageLocators.OPENED_MODAL_CLASS
        