import allure
from pages.base_page import BasePage
from url import ORDER_URL
from locators.order_page_locators import OrderLocators

class OrderPage(BasePage):
    URL = ORDER_URL


    @allure.step('Заполнение полей имя, фамилия, адрес и телефон')
    def fill_form_who_is_the_scooter_for(self, name, surname, adress, phone):

        self.send_keys_to_element(OrderLocators.NAME_FIELD, name)
        self.send_keys_to_element(OrderLocators.SURNAME_FIELD, surname)
        self.send_keys_to_element(OrderLocators.ADRESS_FIELD, adress)
        self.send_keys_to_element(OrderLocators.PHONE_FIELD, phone)

    @allure.step('Выбор станции метро Любянка')  
    def choose_metro_lubyanka(self):    
        self.click_element(OrderLocators.METRO_FIELD)
        self._wait_for_element(OrderLocators.METRO_LUBYANKA)
        self.click_element(OrderLocators.METRO_LUBYANKA) 


    @allure.step('Клик по кнопке Далее')
    def click_next_button(self):
        self.click_element(OrderLocators.NEXT_BUTTON)

    @allure.step('Заполнение поля Когда привезти самокат, дата 27 число')
    def fill_scooter_delivered_27(self):

        self.click_element(OrderLocators.DATE_ORDER_FIELD)
        self._wait_for_element(OrderLocators.DATE_ORDER_27)
        self.click_element(OrderLocators.DATE_ORDER_27)

    @allure.step('Заполнение поля Срок аренды, выбор двое суток')
    def fill_rental_period_2_days(self):
        self.click_element(OrderLocators.RENTAL_PERIOD_FIELD)
        self._wait_for_element(OrderLocators.RENTAL_PERIOD_2_DAYS)
        self.click_element(OrderLocators.RENTAL_PERIOD_2_DAYS) 

    @allure.step('Заполнение поля Цвет самоката, выбор черный жемчуг')
    def choose_colour_black(self):
        self.click_element(OrderLocators.BLACK_PEARL_COLOR)

    @allure.step('Клик по кнопке Заказать')
    def click_order_button(self):
        self.click_element(OrderLocators.ORDER_BUTTON)

    @allure.step('Клик по кнопке Yes')
    def click_yes(self):
        self._wait_for_element(OrderLocators.ORDER_PAGE_HEADER_3)
        self.click_element(OrderLocators.YES_BUTTON)

    @allure.step('Получение текста заголовка формы 3')
    def get_text_from_order(self):  
        return self._wait_for_element(OrderLocators.ORDER_PAGE_HEADER_3).text()

    @allure.step('Получение текста заголовка формы 1')
    def get_text_from_header_1(self):

        return self.get_text_from_element(OrderLocators.ORDER_PAGE_HEADER_1)
    

    @allure.step('Получение текста заголовка формы 4')
    def get_text_from_header_4(self):

        self._wait_for_element(OrderLocators.ORDER_PAGE_HEADER_4)

        return self.get_text_from_element(OrderLocators.ORDER_PAGE_HEADER_4)