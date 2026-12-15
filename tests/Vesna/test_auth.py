import time
from pages.vesna.auth_page import Auth
from allure import epic, feature, story, title, description, dynamic
from config import config2
from pytest import page

class TestLogin:
    @story('Авторизация на Vesna.Маркет')
    @description('Тест проверяет успешную авторизацию')
    def test_auth(self):
        auth = Auth()

        auth.open_browser()
        auth.login(config2.USER_LOGIN)
        auth.password(config2.USER_PASSWORD)
        auth.click_sign_in()






