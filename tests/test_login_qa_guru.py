from selene import browser, be, have
import time
from allure import epic, feature, story, title, description, dynamic
from pytest import mark
from config import config1
from fixtures.page import setup_browser


class TestLogin:
    @story("Авторизация на QA Guru")
    @description("Тест проверяет успешную авторизацию")
    def test_login_qa_guru(self, setup_browser):
        browser.element('[name="email"]').should(be.blank).type(config1.USER_LOGIN)
        browser.element('[name="password"]').should(be.blank).type(config1.USER_PASSWORD).press_enter()
        browser.element('[class="stream-title"]').should(have.text('QA.GURU | Курс-интенсив: ChatGPT для тестировщиков'))
        #('[class="stream-title"]') можем записать проще: ('.stream-title')


    @story("Авторизация на QA Guru")
    @description("Тест проверяет вывод Неверный пароль при неверных логопасах")
    def test_invalid_password(self, setup_browser):
        browser.element('[name="email"]').should(be.blank).type(config1.USER_LOGIN)
        browser.element('[name="password"]').should(be.blank).type('23fff34f').press_enter()
        browser.element('.btn-error').should(have.text('Неверный пароль'))


    @story("Авторизация на QA Guru")
    @description("Тест проверяет вывод Не заполнено поле Пароль при не заполненном пароле")
    def test_empty_password(self, setup_browser):
        browser.element('[name="email"]').should(be.blank).type(config1.USER_LOGIN)
        browser.element('[name="password"]').press_enter()
        browser.element('.btn-error').should(have.text('Не заполнено поле Пароль'))