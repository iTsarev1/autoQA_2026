from selene import have, command
from selene import browser
from config import config2


class Auth:

    def __init__(self):
        self.sign_in_button = browser.element('#kc-login')

    def open_browser(self):
        browser.open("https://vesna-market-dev.etpgpb.dev")
        browser.all('[id^=google_ads][id$=container__]').with_(timeout=1).wait_until(have.size_greater_than_or_equal(3))
        browser.all('[id^=google_ads][id$=container__]').perform(command.js.remove)

    def login(self, value):
        browser.element('#username').type(value)

    def password(self, value):
        browser.element('#password').type(value)

    def click_sign_in(self):
        self.sign_in_button.click()

    def open_main_page(self):
        try:
            browser.should(have.url(config2.MAIN_PAGE_URL))
        except TimeoutError:
            raise AssertionError(f'Не открылась страница {config2.MAIN_PAGE_URL}')

    def invalid_login(self):
        browser.element('#username').type("invalid_login")
        browser.element('.btn-error').should(have.text('Неверный логин или пароль'))