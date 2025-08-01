from selenium.webdriver.common.by import By


class LogInPageLocators:
    LOG_IN = (By.XPATH, "//h1[text()='Войти на сайт']")
    EMAIL_INPUT = (By.XPATH, "//input[@name='email']")
    PASSWORD_INPUT = (By.XPATH, "//input[@name='password']")
    LOG_IN_BUTTON = (By.XPATH, "//button[text()='Войти']")