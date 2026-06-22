import allure

from data import AnswerTextData
from header_text import HeaderText
from locators.main_page_locators import MainLocators
from locators.order_page_locators import OrderLocators
from url import DZEN_URL, ORDER_URL


@allure.title('Тесты для основной страницы')
class TestMainPage:

    @allure.title('Тестирование нажатия верхней кнопки Заказать')
    @allure.description('Переход на страницу оформления заказа при нажатии верхней кнопки Заказать')                     
    def test_top_order_button_click(self, main_page):

        main_page.open()
        main_page.click_top_order_button()

        assert main_page.get_text_from_element(OrderLocators.ORDER_PAGE_HEADER_1) == HeaderText.ORDER_PAGE_HEADER_1_TEXT

    @allure.title('Тестирование нажатия нижней кнопки Заказать')
    @allure.description('Переход на страницу оформления заказа при нажатии нижней кнопки Заказать')
    def test_bottom_order_button_click(self, main_page):

        main_page.open()
        main_page.click_bottom_order_button()

        assert main_page.get_text_from_element(OrderLocators.ORDER_PAGE_HEADER_1) == HeaderText.ORDER_PAGE_HEADER_1_TEXT

    @allure.title('Тестирование перехода на страницу Дзена при нажатии логотипа Yandex')
    @allure.description('Открытие новой вкладки и редирект на стартовую страницу Дзена')
    def test_click_yandex_logo(self, main_page):
    
        main_page.open()
        main_page.click_to_yandex_logo()

        main_page.switch_to_dzen_window()

        assert DZEN_URL in main_page.url, 'Редирект на сайт Дзена не произошел'

    @allure.title('Тестирование соотвестствия выпадающего текста 1 когда нажимаешь на стрелочку выпадающего списка раздела Вопросы о важном') 
    def test_check_important_text_1(self, main_page):

        main_page.open()
        main_page.scroll_to_element(MainLocators.QUESTION_1)

        assert main_page.get_important_text_1() == AnswerTextData.ANSWER_TEXT_1, "Текст не совпадает"


    @allure.title('Тестирование соотвестствия выпадающего текста 2 когда нажимаешь на стрелочку выпадающего списка раздела Вопросы о важном') 
    def test_check_important_text_2(self, main_page):

        main_page.open() 
        main_page.scroll_to_element(MainLocators.QUESTION_2)

        assert main_page.get_important_text_2() == AnswerTextData.ANSWER_TEXT_2, "Текст не совпадает"

    @allure.title('Тестирование соотвестствия выпадающего текста 3 когда нажимаешь на стрелочку выпадающего списка раздела Вопросы о важном') 
    def test_check_important_text_3(self, main_page):

        main_page.open() 
        main_page.scroll_to_element(MainLocators.QUESTION_3)

        assert main_page.get_important_text_3() == AnswerTextData.ANSWER_TEXT_3, "Текст не совпадает"


    @allure.title('Тестирование соотвестствия выпадающего текста 4 когда нажимаешь на стрелочку выпадающего списка раздела Вопросы о важном') 
    def test_check_important_text_4(self, main_page):
        
        main_page.open()
        main_page.scroll_to_element(MainLocators.QUESTION_4)

        assert main_page.get_important_text_4() == AnswerTextData.ANSWER_TEXT_4, "Текст не совпадает"


    @allure.title('Тестирование соотвестствия выпадающего текста 5 когда нажимаешь на стрелочку выпадающего списка раздела Вопросы о важном') 
    def test_check_important_text_5(self, main_page):
        
        main_page.open()
        main_page.scroll_to_element(MainLocators.QUESTION_5)

        assert main_page.get_important_text_5() == AnswerTextData.ANSWER_TEXT_5, "Текст не совпадает"


    @allure.title('Тестирование соотвестствия выпадающего текста 6 когда нажимаешь на стрелочку выпадающего списка раздела Вопросы о важном') 
    def test_check_important_text_6(self, main_page):
        
        main_page.open()
        main_page.scroll_to_element(MainLocators.QUESTION_6)

        assert main_page.get_important_text_6() == AnswerTextData.ANSWER_TEXT_6, "Текст не совпадает"


    @allure.title('Тестирование соотвестствия выпадающего текста 7 когда нажимаешь на стрелочку выпадающего списка раздела Вопросы о важном') 
    def test_check_important_text_7(self, main_page):
        
        main_page.open()
        main_page.scroll_to_element(MainLocators.QUESTION_7)

        assert main_page.get_important_text_7() == AnswerTextData.ANSWER_TEXT_7, "Текст не совпадает"


    @allure.title('Тестирование соотвестствия выпадающего текста 8 когда нажимаешь на стрелочку выпадающего списка раздела Вопросы о важном') 
    def test_check_important_text_8(self, main_page):
        
        main_page.open()
        main_page.scroll_to_element(MainLocators.QUESTION_8)

        assert main_page.get_important_text_8() == AnswerTextData.ANSWER_TEXT_8, "Текст не совпадает"