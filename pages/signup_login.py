from playwright.sync_api import Page


class AuthPage:
    def __init__(self, page: Page):
        self.page = page
        self.btn="#signin2"
        self.username="#sign-username"
        self.password="#sign-password"
        self.signup_btn = "//button[normalize-space()='{}']"
        self.log_btn="#login2"
        self.log_username="#loginusername"
        self.log_password="#loginpassword"

    def signup(self, username: str, password: str):
        self.page.click(self.btn)
        self.page.fill(self.username, username)
        self.page.fill(self.password, password)

    def click_button(self, name: str):
        self.page.locator(self.signup_btn.format(name)).click()

    def login(self, log_username: str, log_password: str):
        self.page.click(self.log_btn)
        self.page.fill(self.log_username, log_username)
        self.page.fill(self.log_password, log_password)









