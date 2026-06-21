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

    @allure.step('Получение текста первого ответа Выпадающего списка «Вопросы о важном»')
    def get_important_text_1(self):
        
        self.click_element(MainLocators.QUESTION_1)

        return self.get_text_from_element(MainLocators.ANSWER_1)


    @allure.step('Получение текста второго ответа Выпадающего списка «Вопросы о важном»')
    def get_important_text_2(self):
        
        self.click_element(MainLocators.QUESTION_2)
        
        return self.get_text_from_element(MainLocators.ANSWER_2)

    @allure.step('Получение текста третьего ответа Выпадающего списка «Вопросы о важном»')
    def get_important_text_3(self):
        
        self.click_element(MainLocators.QUESTION_3)
        
        return self.get_text_from_element(MainLocators.ANSWER_3)


    @allure.step('Получение текста четвертого ответа Выпадающего списка «Вопросы о важном»')
    def get_important_text_4(self):
        
        self.click_element(MainLocators.QUESTION_4)
        
        return self.get_text_from_element(MainLocators.ANSWER_4)



    @allure.step('Получение текста пятого ответа Выпадающего списка «Вопросы о важном»')
    def get_important_text_5(self):
        
        self.click_element(MainLocators.QUESTION_5)
        
        return self.get_text_from_element(MainLocators.ANSWER_5)


    @allure.step('Получение текста шестого ответа Выпадающего списка «Вопросы о важном»')
    def get_important_text_6(self):
        
        self.click_element(MainLocators.QUESTION_6)
        
        return self.get_text_from_element(MainLocators.ANSWER_6)



    @allure.step('Получение текста седьмого ответа Выпадающего списка «Вопросы о важном»')
    def get_important_text_7(self):
        
        self.click_element(MainLocators.QUESTION_7)
        
        return self.get_text_from_element(MainLocators.ANSWER_7)



    @allure.step('Получение текста восьмого ответа Выпадающего списка «Вопросы о важном»')
    def get_important_text_8(self):
        
        self.click_element(MainLocators.QUESTION_8)
        
        return self.get_text_from_element(MainLocators.ANSWER_8)
    
