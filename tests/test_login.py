from pages.login_page import LoginPage
from pages.secure_page import SecurePage
from test_data.users import VALID_USER

# def test_valid_login(page):
#     login_page = LoginPage(page)
#     secure_page = SecurePage(page)

#     login_page.navigate()

#     login_page.login(
#         VALID_USER["username"],
#         VALID_USER["password"]
#     )

#     assert secure_page.success_message_visible()

def test_valid_login(page):

    login_page = LoginPage(page)

    secure_page = SecurePage(page)

    login_page.navigate()

    login_page.login(
        VALID_USER["username"],
        VALID_USER["password"]
    )

    print(secure_page.get_page_title())

    assert secure_page.get_page_title() == "Logged In Successfully | Practice Test Automation"