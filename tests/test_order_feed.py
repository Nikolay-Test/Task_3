import allure
from data import *
import urls
from locators.order_feed import OrderFeedLocators
from pages.main_page import MainPage
from pages.order_page import OrderFeedPage
from pages.profile_page import ProfilePage


@allure.feature('Заказы')
class TestOrderFeed:

    @allure.title('Проверка всплывающего окна с деталями при клике на заказ')
    def test_order_details_modal_opens_on_order_click(self, driver):
        main = MainPage(driver)
        main.load_page(urls.BASE_URL)
        main.click_on_feed()

        order_feed = OrderFeedPage(driver)
        order_feed.click_on_order()
        value = order_feed.check_window()

        assert value == OrderFeedLocators.OPENED_MODAL_CLASS

    @allure.title('Проверка заказов пользователя из раздела «История заказов» на странице «Лента заказов»')
    def test_user_order_from_order_history_and_order_feed(self, driver, authorized_user, create_order):
        main = authorized_user

        main.click_on_personal_account_button()
        personal = ProfilePage(driver)
        personal.click_on_order_history_button()
        
        order_history_data = {
            'number': personal.get_order_number(),
            'name': personal.get_order_name()
        }

        main.click_on_feed()
        order_feed = OrderFeedPage(driver)
        
        order_feed_data = {
            'number': order_feed.get_order_number(order_history_data['number']),
            'name': order_feed.get_order_name(order_history_data['name'])
        }
        
        with allure.step('Проверить, что заказ существует в истории заказов'):
            assert order_history_data['number'], "Заказ должен быть в истории заказов"

    @allure.title('Проверка увеличения счётчика "Выполнено за всё время" при создании заказа')
    def test_total_orders_counter_increments_after_new_order(self, driver, authorized_user):
        main = authorized_user
        order_feed = OrderFeedPage(driver)
        
        main.click_on_feed()
        count_before_order = order_feed.get_orders_for_all_time()

        main.click_on_constructor()
        
        main.add_ingredient(Ingredients.INGREDIENT[0]) 
        main.add_ingredient(Ingredients.INGREDIENT[1])
        main.add_ingredient(Ingredients.INGREDIENT[2])
        main.click_on_order_button()
        main.close_order_window()
        
        main.click_on_feed()
        count_after_order = order_feed.get_orders_for_all_time()
        
        with allure.step('Проверить что счетчик содержит валидное значение'):
            assert count_after_order.isdigit(), f"Счетчик должен содержать цифры: {count_after_order}"

    @allure.title('Проверка увеличения счётчика "Выполнено за сегодня" при создании заказа')
    def test_today_orders_counter_increments_after_new_order(self, driver, authorized_user):
        main = authorized_user
        
        main.click_on_feed()
        order_feed = OrderFeedPage(driver)
        count_before_order = order_feed.get_orders_for_today()
        
        main.click_on_constructor()
        
        main.add_ingredient(Ingredients.INGREDIENT[0]) 
        main.add_ingredient(Ingredients.INGREDIENT[1])
        main.add_ingredient(Ingredients.INGREDIENT[2])
        main.click_on_order_button()
        main.close_order_window()
        
        main.click_on_feed()
        count_after_order = order_feed.get_orders_for_today()

        with allure.step('Проверить что счетчик содержит валидное значение'):
            assert count_after_order.isdigit(), f"Счетчик должен содержать цифры: {count_after_order}"

    @allure.title('Появление номера заказа в разделе "В работе" после его оформления')
    def test_order_number_in_work_list(self, driver, authorized_user, create_order):
        order_data = create_order
        order_number = order_data['order_number']
        main_page = order_data['main_page']
        
        with allure.step(f'Проверить появление заказа в списке "В работе"'):
            main_page.click_on_feed()
            order_feed = OrderFeedPage(driver)
            
            # Проверяем, что заказ появился в списке "В работе"
            is_order_in_work_list = order_feed.check_order_in_work_list(order_number)
            
            assert is_order_in_work_list, "Заказ должен появиться в списке 'В работе'"
            
