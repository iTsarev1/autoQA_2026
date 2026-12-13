import time
from asyncio import timeout

import selenium
from selenium.webdriver.common.by import By
from pages.vesna.auth import Auth


def test_auth():
    auth = Auth()

    auth.open_browser()
    auth.login("dthrth")
    auth.password("ваерв")
    auth.click_sign_in()
    time.sleep(2)




