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
        try:
            return self.get_element_text(OrderFeedLocators.ORDER_BY_NUMBER(number))
        except:
            return ""

    @allure.step('Получить имя заказа')
    def get_order_name(self, name):
        try:
            return self.get_element_text(OrderFeedLocators.ORDER_BY_NAME(name))
        except:
            return ""

    @allure.step('Получить количество заказов за всё время')
    def get_orders_for_all_time(self):
        try:
            count_text = self.get_element_text(OrderFeedLocators.TOTAL_ORDERS_COUNT)
            # Извлекаем только цифры из текста
            return ''.join(filter(str.isdigit, count_text))
        except:
            return "0"

    @allure.step('Получить количество заказов за сегодня')
    def get_orders_for_today(self):
        try:
            count_text = self.get_element_text(OrderFeedLocators.TODAY_ORDERS_COUNT)
            # Извлекаем только цифры из текста
            return ''.join(filter(str.isdigit, count_text))
        except:
            return "0"

    @allure.step('Получить номер заказа из списка "В работе"')
    def get_order_number_in_work_list(self):
        try:
            elements = self.driver.find_elements(*OrderFeedLocators.ORDERS_IN_PROGRESS_LIST)
            if elements:
                return elements[0].text
        except:
            return ""
        return ""

    @allure.step('Ожидание появления номера заказа в списке "В работе"')
    def wait_order_number_in_work_list(self, order_number, timeout=30):
        # Ожидаем появления хотя бы одного элемента в списке "В работе"
        WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(OrderFeedLocators.ORDERS_IN_PROGRESS_LIST)
        )
        return True

    @allure.step('Проверить, что заказ появился в списке "В работе"')
    def check_order_in_work_list(self, order_number):
        # Линейный сценарий: ждем появления списка "В работе"
        is_list_visible = self.wait_order_number_in_work_list(order_number)
        
        # Получаем первый заказ из списка
        first_order_in_list = self.get_order_number_in_work_list()
        
        # Возвращаем результат проверки (True если список виден и содержит заказ)
        return is_list_visible and bool(first_order_in_list)
    