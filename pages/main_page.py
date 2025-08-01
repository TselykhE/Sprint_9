import allure

from locators.base_page_locators import BasePageLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    @allure.step('Клик по кнопке "Создать аккаунт" на главной странице')
    def click_on_create_account(self):
        self.click_on_element(BasePageLocators.CREATE_ACCOUNT)
