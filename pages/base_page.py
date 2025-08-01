import allure
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.timeout = 10
        self.wait = WebDriverWait(self.driver, self.timeout)

    @allure.step('Переход по урлу')
    def go_to_url(self, url):
        self.driver.get(url)

    @allure.step('Поиск элемента с ожиданием')
    def find_element_and_wait(self, locator):
        self.wait.until(ec.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)

    @allure.step('Ожидание скрытия элемента')
    def wait_for_invisibility_of_element(self, locator):
        self.wait.until(ec.invisibility_of_element_located(locator))
        return self.driver.find_element(*locator)

    @allure.step('Клик по элементу')
    def click_on_element(self, locator):
        self.wait.until(ec.element_to_be_clickable(locator))
        return self.driver.find_element(*locator).click()

    @allure.step('Получить текст элемента')
    def text_element(self, locator):
        return self.find_element_and_wait(locator).text

    @allure.step("Форматирование локатора")
    def format_locator(self, locator_1, num):
        method, locator = locator_1
        locator = locator.format(num)
        return method, locator

    @allure.step('Скролл к элементу')
    def scroll_to_element(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step('Добавить текст')
    def add_text(self, locator, text):
        self.find_element_and_wait(locator).send_keys(text)

    @allure.step('Переместить фокус')
    def remove_focus(self):
        self.driver.execute_script("document.body.click();")

    @allure.step('Переключиться на последнюю страницу')
    def switch_to(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])

    @allure.step('Ожидание урл')
    def wait_for_url_to_be(self, url):
        return self.wait.until(ec.url_to_be(url))

    @allure.step('Получить текущий урл')
    def get_current_url(self):
        return self.driver.current_url

    @allure.step('Ожидание кликабельности элемента')
    def wait_for_element_to_be_clickable(self, locator):
        self.wait.until(ec.element_to_be_clickable(locator))

    @allure.step('Клик по элементу с цепочкой действий')
    def click_on_element_with_actionchains(self, locator):
        element = self.driver.find_element(*locator)
        ActionChains(self.driver).click(element).perform()

    @allure.step('Перетаскивание')
    def drag_and_drop(self, source_locator, target_locator):
        source = self.wait.until(ec.presence_of_element_located(source_locator))
        target = self.wait.until(ec.presence_of_element_located(target_locator))
        ActionChains(self.driver).drag_and_drop(source, target).perform()

    @allure.step('Ожидание скрытия элемента')
    def wait_until_element_disappears(self, locator):
        self.wait.until(ec.invisibility_of_element_located(locator))

    @allure.step('Ожидание значения заказа для замены')
    def wait_for_order_number_to_change(self, locator, old_number: int):
        self.wait.until_not(ec.text_to_be_present_in_element(locator, str(old_number)))
