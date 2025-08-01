from pathlib import Path

import allure

from data import *
from locators.create_recipe_page_locators import CreateRecipeLocators
from pages.base_page import BasePage
from pages.log_in_page import LogInPage


class CreateRecipePage(BasePage):
    @allure.step('Авторизация')
    def log_in(self, driver):
        email = LOG_IN_DATA['email']
        password = LOG_IN_DATA['password']

        loginpage = LogInPage(driver)
        loginpage.go_to_url(Urls.BASE_URL)
        loginpage.fill_log_in_form(email, password)
        loginpage.click_on_log_in_button()

    @allure.step('Клик по кнопке "Создать рецепт"')
    def click_create_recipe(self):
        self.wait_for_element_to_be_clickable(CreateRecipeLocators.CREATE_RECIPE)
        self.click_on_element(CreateRecipeLocators.CREATE_RECIPE)

    @allure.step('Заполнение форм рецепта и клик по кнопке "Cоздать рецепт"')
    def fill_and_create_recipe(self, name, time, description):
        self.add_text(CreateRecipeLocators.RECIPE_NAME_INPUT, name)

        self.add_text(CreateRecipeLocators.INGREDIENT_NAME_INPUT, 'молоко')
        self.click_on_element(CreateRecipeLocators.MILK)
        self.add_text(CreateRecipeLocators.INGREDIENT_AMOUNT_INPUT, '100')
        self.click_on_element(CreateRecipeLocators.ADD_INGREDIENT_BUTTON)

        self.add_text(CreateRecipeLocators.INGREDIENT_NAME_INPUT, 'яйца куриные')
        self.click_on_element(CreateRecipeLocators.EGGS)
        self.add_text(CreateRecipeLocators.INGREDIENT_AMOUNT_INPUT, '150')
        self.click_on_element(CreateRecipeLocators.ADD_INGREDIENT_BUTTON)

        self.add_text(CreateRecipeLocators.COOKING_TIME_INPUT, time)

        self.add_text(CreateRecipeLocators.DESCRIPTION_INPUT, description)

        project_root = Path(__file__).resolve().parent.parent
        file_path = project_root / "assets" / "omlet.jpg"
        file_input = self.driver.find_element(*CreateRecipeLocators.IMAGE_UPLOAD_INPUT)
        file_input.send_keys(str(file_path))

        self.click_on_element(CreateRecipeLocators.CREATE_RECIPE_BUTTON)
