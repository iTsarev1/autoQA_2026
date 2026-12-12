from selene import have, command
from selene import browser


class Auth:

    def __init__(self):
        pass

    def open_browser(self):
        browser.open("https://vesna-market-dev.etpgpb.dev")

    def login(self, value):
        browser.element('#username').type(value)

    def password(self, value):
        browser.element('#password').type(value)

    def button_auth(self):
        browser.click('#kc-login')
