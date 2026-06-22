import allure
import pytest
from data import AnswerTextData
from header_text import HeaderText
from locators.main_page_locators import MainLocators
from locators.order_page_locators import OrderLocators
from url import DZEN_URL, ORDER_URL


DATA = [
    (MainLocators.QUESTION_1, MainLocators.ANSWER_1, AnswerTextData.ANSWER_TEXT_1, 'Цена и оплата'),
    (MainLocators.QUESTION_2, MainLocators.ANSWER_2, AnswerTextData.ANSWER_TEXT_2, 'Несколько самокатов'),
    (MainLocators.QUESTION_3, MainLocators.ANSWER_3, AnswerTextData.ANSWER_TEXT_3, 'Расчет аренды'),
    (MainLocators.QUESTION_4, MainLocators.ANSWER_4, AnswerTextData.ANSWER_TEXT_4, 'Самокат сегодня'),
    (MainLocators.QUESTION_5, MainLocators.ANSWER_5, AnswerTextData.ANSWER_TEXT_5, 'Продление'),
    (MainLocators.QUESTION_6, MainLocators.ANSWER_6, AnswerTextData.ANSWER_TEXT_6, 'Зарядка'),
    (MainLocators.QUESTION_7, MainLocators.ANSWER_7, AnswerTextData.ANSWER_TEXT_7, 'Отмена заказа'),
    (MainLocators.QUESTION_8, MainLocators.ANSWER_8, AnswerTextData.ANSWER_TEXT_8, 'Жизнь за МКАДом'),
]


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

    @allure.title('Тестирование соответствия выпадающего текста при нажатии на стрелочку выпадающего списка раздела Вопросы о важном')
    @pytest.mark.parametrize("question, answer, expected_text, test_id", DATA,
                         ids=['Вопрос 1: Цена и оплата', 'Вопрос 2: Несколько самокатов', 
                              'Вопрос 3: Расчет аренды', 'Вопрос 4: Самокат сегодня',
                              'Вопрос 5: Продление', 'Вопрос 6: Зарядка',
                              'Вопрос 7: Отмена заказа', 'Вопрос 8: Жизнь за МКАДом'])
    
    def test_check_important_text(self, main_page, question, answer, expected_text, test_id):

        main_page.open()

        main_page.scroll_to_element(question)
        actual_text = main_page.get_important_text(question, answer)
        
        assert actual_text == expected_text, 'Текст не совпадает'