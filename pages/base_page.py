import allure
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from seletools.actions import drag_and_drop
from data import TIMEOUT
from locators.main_page import MainPageLocators
from selenium.common.exceptions import NoSuchElementException, TimeoutException, ElementClickInterceptedException


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Загрузка страницы')
    def load_page(self, page):
        self.driver.get(page)

    @allure.step('Возврат текущего URL')
    def get_url(self):
        return self.driver.current_url

    @allure.step('Ожидание невидимости элемента')
    def wait_for_element_hide(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(EC.invisibility_of_element_located(locator))

    @allure.step('Ожидание видимости элемента')
    def wait_for_element(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))

    @allure.step('Подождать кликабельность элемента')
    def wait_for_element_clicked(self, locator, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(EC.element_to_be_clickable(locator))

    @allure.step('Ожидание текста внутри элемента')
    def wait_for_text_in_element(self, locator, text, timeout=TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(EC.text_to_be_present_in_element(locator, text))

    @allure.step('Кликнуть на элемент')
    def click_on_element(self, locator, timeout=TIMEOUT):
        # Ждем пока оверлей станет невидимым
        try:
            WebDriverWait(self.driver, 5).until(
                EC.invisibility_of_element_located(MainPageLocators.MODAL_OVERLAY)
            )
        except TimeoutException:
            # Если оверлей все еще виден после 5 секунд, продолжаем
            pass
        except:
            # Любые другие исключения игнорируем
            pass
        
        element = self.wait_for_element_clicked(locator, timeout)
        element.click()

    @allure.step('Ожидание скрытия оверлея по СSS свойству элемента')
    def waiting_for_window_overlay_to_hide_by_css_property(self, property_name, property_value,
                                                            property_value_2, timeout=TIMEOUT):
        def condition(driver):
            element = driver.find_element(*MainPageLocators.MODAL_OVERLAY)
            return (element.value_of_css_property(property_name) == property_value
                    and element.value_of_css_property(property_name) != property_value_2)

        return WebDriverWait(self.driver, timeout).until(condition)

    @allure.step('Кликнуть на элемент c ожиданием скрытия оверлея')
    def click_on_element_with_wait_overlay(self, locator, property_name, property_value,
                                            property_value_2, timeout=TIMEOUT):
        self.waiting_for_window_overlay_to_hide_by_css_property(property_name, property_value, property_value_2)
        element = self.wait_for_element_clicked(locator, timeout)
        element.click()

    @allure.step('Ввести текст в поле ввода')
    def send_keys_to_input(self, locator, keys, timeout=TIMEOUT):
        element = self.wait_for_element(locator, timeout)
        element.clear()
        element.send_keys(keys)

    @allure.step('Получить значение элемента')
    def get_element_value(self, locator, value, timeout=TIMEOUT):
        element = self.wait_for_element(locator, timeout)
        return element.get_attribute(value)

    @allure.step('Получить текст элемента')
    def get_element_text(self, locator, timeout=TIMEOUT):
        element = self.wait_for_element(locator, timeout)
        return element.text

    @allure.step('Перетащить элемент')
    def drag_and_drop_element(self, source_locator, target_locator):
        source = self.wait_for_element(source_locator)
        target = self.wait_for_element(target_locator)
        drag_and_drop(self.driver, source, target)
        