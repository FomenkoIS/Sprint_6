import allure
from pages.base_page import BasePage
from url import MAIN_URL
from locators.main_page_locators import MainLocators
from locators.dzen_locator import DzenLocator

class MainPage(BasePage):
    URL = MAIN_URL

    @allure.step('Клик по верхней кнопке Заказать')
    def click_top_order_button(self):
        self.click_element(MainLocators.ORDER_BUTTON_TOP)

    @allure.step('Клик по нижней кнопке Заказать')
    def click_bottom_order_button(self):

        self.scroll_to_element(MainLocators.ORDER_BUTTON_BOTTOM)
        self.click_element(MainLocators.ORDER_BUTTON_BOTTOM)

    @allure.step('Клик по логотипу Yandex')
    def click_to_yandex_logo(self):
        self.click_element(MainLocators.LOGO_YANDEX)

    @allure.step('Переход на вкладку Dzen')
    def switch_to_dzen_window(self):

        self.switch_to_new_window()
        self._wait_for_element(DzenLocator.SEARCH_BUTTON)

    @allure.step('Клик по вопросу и получение текста ответа')
    def get_important_text(self, question_locator, answer_locator):
        
        self.click_element(question_locator)
    
        return self.get_text_from_element(answer_locator)
    
