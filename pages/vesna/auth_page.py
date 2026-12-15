from selene import have, command
from selene import browser
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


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
        WebDriverWait(self.driver, 10).until(EC.url_contains("marketplaces"))
        # жди до 15 сек, пока не откроется урл с "marketplaces"