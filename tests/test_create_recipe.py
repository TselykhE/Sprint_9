import allure

from conftests import *
import data
from pages.create_recipe_page import CreateRecipePage
from locators.create_recipe_page_locators import CreateRecipeLocators


class TestRecipes:
    @allure.title('Тест создания рецепта')
    def test_create_recipe(self, driver):
        recipepage = CreateRecipePage(driver)
        recipepage.log_in(driver)
        recipepage.click_create_recipe()
        recipe = data.RECIPE
        expected_recipe_name = recipe['name']
        recipepage.fill_and_create_recipe(**data.RECIPE)
        actual_recipe_name = recipepage.text_element(CreateRecipeLocators.RECIPE_TITLE)

        assert recipepage.find_element_and_wait(CreateRecipeLocators.RECIPE_TITLE)
        assert expected_recipe_name == actual_recipe_name
