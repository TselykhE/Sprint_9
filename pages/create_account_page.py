import allure

from locators.create_account_page_locators import CreateAccountLocators
from pages.base_page import BasePage


class CreateAccountPage(BasePage):
    @allure.step('Добавить имя')
    def set_first_name(self, name):
        self.add_text(CreateAccountLocators.FIRST_NAME_INPUT, name)

    @allure.step('Добавить фамилию')
    def set_last_name(self, last_name):
        self.add_text(CreateAccountLocators.LAST_NAME_INPUT, last_name)

    @allure.step('Добавить имя пользователя')
    def set_username(self, username):
        self.add_text(CreateAccountLocators.USERNAME_INPUT, username)

    @allure.step('Добавить email')
    def set_email(self, email):
        self.add_text(CreateAccountLocators.EMAIL_INPUT, email)

    @allure.step('Добавить пароль')
    def set_password(self, password):
        self.add_text(CreateAccountLocators.PASSWORD_INPUT, password)

    @allure.step('Заполнить форму создания аккаунта')
    def fill_create_account_form(self, first_name, last_name, username, email, password):
        self.set_first_name(first_name)
        self.set_last_name(last_name)
        self.set_username(username)
        self.set_email(email)
        self.set_password(password)

    @allure.step('Клик по кнопке "Создать аккаунт"')
    def click_on_create_account(self):
        self.click_on_element(CreateAccountLocators.CREATE_ACCOUNT_BUTTON)
