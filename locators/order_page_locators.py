from selenium.webdriver.common.by import By

class OrderLocators:
    ORDER_PAGE_HEADER_1 = (By.XPATH, "//div[text()='Для кого самокат']")
    NAME_FIELD = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME_FIELD = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADRESS_FIELD = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_FIELD = (By.XPATH, "//input[@placeholder='* Станция метро']")
    PHONE_FIELD = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")
    METRO_SOKOLNIKI = (By.XPATH, "//div[text()='Сокольники']")
    METRO_LUBYANKA = (By.XPATH, "//div[text()='Лубянка']")



    ORDER_PAGE_HEADER_2 = (By.XPATH, "//div[text()='Про аренду']")
    DATE_ORDER_FIELD = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    DATE_ORDER_27 = (By.XPATH, "//div[text()='27']")
    RENTAL_PERIOD_FIELD = (By.CLASS_NAME, "Dropdown-placeholder")
    RENTAL_PERIOD_2_DAYS = (By.XPATH, "//div[text()='двое суток']")
    BLACK_PEARL_COLOR = (By.ID, "black")
    ORDER_BUTTON = (By.XPATH, "//div[@class='Order_Buttons__1xGrp']/button[text()='Заказать']")

    ORDER_PAGE_HEADER_3 = (By.XPATH, "//div[text()='Хотите оформить заказ?']")
    YES_BUTTON = (By.XPATH, "//button[text()='Да']")


    ORDER_PAGE_HEADER_4 = (By.XPATH, "//div[text()='Заказ оформлен']")
    ORDER_STATUS_BUTTON = (By.XPATH, '//button[text()="Посмотреть статус"]')