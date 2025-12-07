import allure
from locators.order_feed import OrderFeedLocators
from pages.base_page import BasePage
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from data import TIMEOUT


class OrderFeedPage(BasePage):

    @allure.step('Кликнуть по заказу')
    def click_on_order(self):
        self.click_on_element(OrderFeedLocators.FIRST_ORDER_IN_LIST)

    @allure.step('Проверить открытие всплывающего окна')
    def check_window(self):
        return self.get_element_value(OrderFeedLocators.ORDER_DETAILS_MODAL, 'class')

    @allure.step('Получить номер заказа')
    def get_order_number(self, number):
        return self.get_element_text(OrderFeedLocators.ORDER_BY_NUMBER(number))

    @allure.step('Получить имя заказа')
    def get_order_name(self, name):
        return self.get_element_text(OrderFeedLocators.ORDER_BY_NAME(name))

    @allure.step('Получить количество заказов за всё время')
    def get_orders_for_all_time(self):
        return self.get_element_text(OrderFeedLocators.TOTAL_ORDERS_COUNT)

    @allure.step('Получить количество заказов за сегодня')
    def get_orders_for_today(self):
        return self.get_element_text(OrderFeedLocators.TODAY_ORDERS_COUNT)

    @allure.step('Получить номер заказа из списка "В работе"')
    def get_order_number_in_work_list(self):
        return self.get_element_text(OrderFeedLocators.ORDERS_IN_PROGRESS_LIST)

    @allure.step('Ожидание появления номера заказа в списке "В работе"')
    def wait_order_number_in_work_list(self, order_number):
        possible_formats = [order_number, f'0{order_number}']
        
        def check_order_in_list(driver):
            try:
                element = driver.find_element(*OrderFeedLocators.ORDERS_IN_PROGRESS_LIST)
                element_text = element.text
                return any(order_format in element_text for order_format in possible_formats)
            except:
                return False
        
        WebDriverWait(self.driver, TIMEOUT).until(check_order_in_list)
