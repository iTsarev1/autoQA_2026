import allure

from pages.vesna.auth_page import Auth
from allure import epic, feature, story, title, description, dynamic
from config import config2


class TestLogin:
    @story('Авторизация на Vesna.Маркет')
    @description('Тест проверяет успешную авторизацию')
    def test_auth(self):
        auth = Auth()

        auth.open_browser()
        with allure.step("Ввести логин и пароль"):
            auth.login(config2.USER_LOGIN)
            auth.password(config2.USER_PASSWORD)
        with allure.step("Нажать кнопку Войти"):
            auth.click_sign_in()
        with allure.step("Проверка, что открылась основная страница после авторизации"):
            auth.open_main_page()

    @story("Авторизация на Vesna.Маркет")
    @description("Тест проверяет, что при неверном логине выводится ошибка")
    def test_auth_invalid_login(self):
        auth = Auth()

        auth.open_browser()
        with allure.step("Ввод невалидного значения в поле логин"):
            auth.login("dfghrths")
        with allure.step("Выводится ошибка, что не верные логин или пароль"):
            browser.element('#element')
