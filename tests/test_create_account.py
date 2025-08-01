import allure

from conftests import *
from data import *
from helper import *
from pages.main_page import MainPage
from pages.create_account_page import CreateAccountPage
from locators.log_in_page_locators import LogInPageLocators


class TestCreateAccount:
    @allure.title('Тест создания аккаунта')
    def test_create_account(self, driver):
        mainpage = MainPage(driver)
        mainpage.go_to_url(Urls.BASE_URL)
        mainpage.click_on_create_account()

        capage = CreateAccountPage(driver)
        capage.fill_create_account_form(**create_data())
        capage.click_on_create_account()

        assert capage.wait_for_url_to_be(Urls.LOG_IN_URL)
        assert capage.find_element_and_wait(LogInPageLocators.LOG_IN)
