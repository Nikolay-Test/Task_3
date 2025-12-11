import allure
from locators.profile import ProfileLocators
from locators.main_page import MainPageLocators
from pages.base_page import BasePage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class ProfilePage(BasePage):

    @allure.step('Кликнуть по кнопке "История заказов"')
    def click_on_order_history_button(self):
        self.click_on_element(ProfileLocators.ORDER_HISTORY_LINK)

    @allure.step('Ожидание загрузки Личного Кабинета')
    def wait_for_load_page(self):
        self.wait_for_element(ProfileLocators.ORDER_HISTORY_LINK)

    @allure.step('Кликнуть по кнопке "Выход"')
    def click_on_logout_button(self):
        self.click_on_element(ProfileLocators.LOGOUT_BUTTON)

    @allure.step('Получить номер заказа')
    def get_order_number(self):
        return self.get_element_text(ProfileLocators.ORDER_NUMBER)

    @allure.step('Получить имя заказа')
    def get_order_name(self):
        return self.get_element_text(ProfileLocators.ORDER_NAME)
    
    