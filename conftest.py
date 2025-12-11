import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from data import *
from helpers import AuthMethods
from helpers import UserMethods
from pages.main_page import MainPage
from pages.login_page import LoginPage
import urls
import re


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    browser = None
    if request.param == 'chrome':
        browser = webdriver.Chrome()
    elif request.param == 'firefox':
        firefox_options = FirefoxOptions()
        firefox_options.add_argument('--no-sandbox')
        firefox_options.add_argument('--disable-dev-shm-usage')
        firefox_options.add_argument('--disable-gpu')
        firefox_options.add_argument('--window-size=1920,1080')
        browser = webdriver.Firefox(options=firefox_options)
    
    browser.maximize_window()
    yield browser
    browser.quit()


@pytest.fixture
def create_and_delete_user():
    user_data = Data.user_body()
    UserMethods.registration_user(user_data)
    yield user_data
    token = AuthMethods.get_tokens(user_data)
    UserMethods.delete_user(token)

@pytest.fixture
def authorized_user(driver, create_and_delete_user):
    main = MainPage(driver)
    main.load_page(urls.LOGIN_URL)
    main.click_on_personal_account_button()
    LoginPage(driver).authorization(create_and_delete_user['email'], create_and_delete_user['password'])
    return main 

@pytest.fixture
def create_order(authorized_user):
    authorized_user.add_ingredient(Ingredients.INGREDIENT[0]) 
    authorized_user.add_ingredient(Ingredients.INGREDIENT[1])
    authorized_user.add_ingredient(Ingredients.INGREDIENT[2])
    authorized_user.click_on_order_button()
    order_number = authorized_user.get_order_number()
    authorized_user.close_order_window()
    return {
        "main_page": authorized_user,
        "order_number": order_number
    }
