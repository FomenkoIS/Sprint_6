import pytest
import allure
from locators.order_page_locators import OrderLocators
from locators.main_page_locators import MainLocators


@allure.title('Тесты страницы оформления заказа')
class TestOrderPage:

    TEST_DATA = [
        ("Дима", "Ракетов", "Коммунистическая 15", "79999999999"),
        ("Петя", "Пулев", "Советов 1917", "79998888888")
    ]
    
    @allure.title('Тестирование успешного оформления заказаза')
    @allure.description('Успешное оформление заказа с заранее подготовленными данными')
    @pytest.mark.parametrize("name, surname, adress, phone", TEST_DATA)
    def test_order_success(self, main_page, order_page, name, surname, adress, phone):

        main_page.open()
        main_page.click_top_order_button()

        order_page._wait_for_element(OrderLocators.ORDER_PAGE_HEADER_1)
        order_page.fill_form_who_is_the_scooter_for(name, surname, adress, phone)
        order_page.choose_metro_lubyanka()
        order_page.click_element(OrderLocators.NEXT_BUTTON)

        order_page._wait_for_element(OrderLocators.ORDER_PAGE_HEADER_2)
        order_page.fill_scooter_delivered_27()
        order_page.fill_rental_period_2_days()
        order_page.choose_colour_black()
        order_page.click_order_button()
      
        order_page._wait_for_element(OrderLocators.ORDER_PAGE_HEADER_3)
        order_page.click_yes()

        success_message = order_page.get_text_from_header_4()
        
        assert 'Заказ оформлен' in success_message, 'Заказ не оформлен'

    @allure.title('Тестирование перехода на главную страницу при нажатии на логотип Самокат')
    @allure.description('Переход на главную страницу со страницы оформления заказа при нажатии на логотип Самоката')
    def test_click_scooter_logo(self, order_page, main_page):

        order_page.open()
        order_page.click_element(MainLocators.LOGO_SCOOTER)

        main_header = main_page._wait_for_element(MainLocators.MAIN_HEADER)

        assert main_header.is_displayed(), 'Главная страница не загрузилась после клика по логотипу'
