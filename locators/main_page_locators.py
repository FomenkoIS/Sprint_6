from selenium.webdriver.common.by import By

class MainLocators:

    MAIN_HEADER = (By.XPATH, "//div[contains(text(), 'Самокат')]")
    ORDER_BUTTON_TOP = (By.XPATH, "//div[@class='Header_Nav__AGCXC']/button[text()='Заказать']")
    ORDER_BUTTON_BOTTOM = (By.XPATH, "//div[@class='Home_FinishButton__1_cWm']/button")
    LOGO_YANDEX = (By.XPATH, "//a[@href='//yandex.ru']")
    LOGO_SCOOTER = (By.XPATH, '//a[@href="/"]')

    QUESTION_1 = (By.XPATH, "//*[contains(text(),'Сколько это стоит')]")
    ANSWER_1 = (By.XPATH, "//*[contains(text(),'Сутки — 400 рублей')]")

    QUESTION_2 = (By.XPATH, "//*[contains(text(),'Хочу сразу несколько самокатов')]")
    ANSWER_2 = (By.XPATH, "//*[contains(text(),'один заказ — один самокат')]")

    QUESTION_3 = (By.XPATH, "//*[contains(text(),'Как рассчитывается время аренды')]")
    ANSWER_3 = (By.XPATH, "//*[contains(text(),'Отсчёт времени аренды начинается')]")

    QUESTION_4 = (By.XPATH, "//*[contains(text(),'Можно ли заказать самокат прямо на сегодня')]")
    ANSWER_4 = (By.XPATH, "//*[contains(text(),'Только начиная с завтрашнего дня')]")

    QUESTION_5 = (By.XPATH, "//*[contains(text(),'Можно ли продлить заказ или вернуть самокат раньше')]")
    ANSWER_5 = (By.XPATH, "//*[contains(text(),'всегда можно позвонить в поддержку')]")

    QUESTION_6 = (By.XPATH, "//*[contains(text(),'Вы привозите зарядку вместе с самокатом')]")
    ANSWER_6 = (By.XPATH, "//*[contains(text(),'Самокат приезжает к вам с полной зарядкой')]")

    QUESTION_7 = (By.XPATH, "//*[contains(text(),'Можно ли отменить заказ')]")
    ANSWER_7 = (By.XPATH, "//*[contains(text(),'пока самокат не привезли')]")

    QUESTION_8 = (By.XPATH, "//*[contains(text(),'Я жизу за МКАДом')]")
    ANSWER_8 = (By.XPATH, "//*[contains(text(),'Всем самокатов!')]")