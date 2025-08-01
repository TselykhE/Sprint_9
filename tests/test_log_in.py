import allure

from conftests import *
from data import *
from locators.create_recipe_page_locators import CreateRecipeLocators
from pages.log_in_page import LogInPage


class TestLogIn:
    @allure.title('Тест авторизации и открытия главной страницы')
    def test_log_in(self,driver):

        email = LOG_IN_DATA['email']
        password = LOG_IN_DATA['password']

        loginpage = LogInPage(driver)
        loginpage.go_to_url(Urls.BASE_URL)
        loginpage.fill_log_in_form(email, password)
        loginpage.click_on_log_in_button()

        assert loginpage.wait_for_url_to_be(Urls.RECIPES_URL)
        assert loginpage.find_element_and_wait(CreateRecipeLocators.LOGOUT_BUTTON)
