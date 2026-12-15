import time
from pages.vesna.auth import Auth


def test_auth():
    auth = Auth()

    auth.open_browser()
    auth.login("dthrth")
    auth.password("ваерв")
    auth.click_sign_in()
    time.sleep(2)




