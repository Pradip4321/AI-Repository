from playwright.sync_api import Page


class LoginPage:
    
    def __init__(self, page: Page):
        self.page = page
        # Locators
        self.login_link = "link, name=\"Hello, sign in Account & Lists\""
        self.email_textbox = "textbox, name=\"Enter mobile number or email\""
        self.continue_button = "button, name=\"Continue\""
        self.password_textbox = "textbox, name=\"Password\""
        self.signin_button = "button, name=\"Sign in\""
    
    def click_login_link(self):
        """Click on the login link"""
        self.page.get_by_role("link", name="Hello, sign in Account & Lists").click()
    
    def enter_email_or_mobile(self, email_or_mobile: str):
        """Enter email or mobile number"""
        self.page.get_by_role("textbox", name="Enter mobile number or email").fill(email_or_mobile)
    
    def click_continue(self):
        """Click continue button"""
        self.page.get_by_role("button", name="Continue").click()
    
    def enter_password(self, password: str):
        """Enter password"""
        self.page.get_by_role("textbox", name="Password").fill(password)
    
    def click_signin(self):
        """Click sign in button"""
        self.page.get_by_role("button", name="Sign in", exact=True).click()
    
    def login(self, email_or_mobile: str, password: str):
        """Complete login flow"""
        self.click_login_link()
        self.enter_email_or_mobile(email_or_mobile)
        self.click_continue()
        self.enter_password(password)
        self.click_signin()
