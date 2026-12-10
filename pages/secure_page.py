class SecurePage:

    def __init__(self, page):
        self.page = page

    def get_page_title(self):

        self.page.wait_for_url("**/logged-in-successfully/")

        return self.page.title()