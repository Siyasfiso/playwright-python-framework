class LoginPage:

    URL = "https://practicetestautomation.com/practice-test-login/"

    def __init__(self, page):
        self.page = page

    def navigate(self):
        self.page.goto(self.URL)

    def enter_username(self, username):
        self.page.fill("#username", username)

    def enter_password(self, password):
        self.page.fill("#password", password)

    def click_submit(self):
        self.page.click("#submit")

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_submit()