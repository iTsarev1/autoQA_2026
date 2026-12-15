import time
from pages.vesna.auth_page import Auth
from allure import epic, feature, story, title, description, dynamic
from config import Config_Vesna_Market


class TestLogin:
    @story('Авторизация на Vesna.Маркет')
    @description('Тест проверяет успешную авторизацию')
    def test_auth(self):
        auth = Auth()

        auth.open_browser()
        auth.login("dthrth")
        auth.password("ваерв")
        auth.click_sign_in()
        time.sleep(2)




