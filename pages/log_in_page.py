import allure

from locators.log_in_page_locators import LogInPageLocators
from pages.base_page import BasePage


class LogInPage(BasePage):
    @allure.step('Добавить email')
    def set_log_in_email(self, email):
        self.wait_for_element_to_be_clickable(LogInPageLocators.EMAIL_INPUT)
        self.add_text(LogInPageLocators.EMAIL_INPUT, email)

    @allure.step('Добавить пароль')
    def set_log_in_password(self, password):
        self.wait_for_element_to_be_clickable(LogInPageLocators.PASSWORD_INPUT)
        self.add_text(LogInPageLocators.PASSWORD_INPUT, password)

    @allure.step('Заполнить форму входа')
    def fill_log_in_form(self, email, password):
        self.wait_for_element_to_be_clickable(LogInPageLocators.EMAIL_INPUT)
        self.wait_for_element_to_be_clickable(LogInPageLocators.PASSWORD_INPUT)
        self.set_log_in_email(email)
        self.set_log_in_password(password)

    @allure.step('Клик по кнопке "Войти"')
    def click_on_log_in_button(self):
        self.click_on_element(LogInPageLocators.LOG_IN_BUTTON)
