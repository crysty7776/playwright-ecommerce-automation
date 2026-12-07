from Pages.base_page import BasePage

class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.signup_name_input = "input[data-qa='signup-name']"
        self.signup_email_input = "input[data-qa='signup-email']"
        self.signup_button = "button[data-qa='signup-button']"
        self.signup_error_message = "text=Email Address already exist!"

        
        self.login_email_input = "input[data-qa='login-email']"
        self.login_password_input = "input[data-qa='login-password']"
        self.login_button = "button[data-qa='login-button']"
        self.login_error_message = "text=Your email or password is incorrect!"

    def fill_signup_form(self, name: str, email: str):
        self.fill_element(self.signup_name_input, name)
        self.fill_element(self.signup_email_input, email)
        self.click_element(self.signup_button)

    def login(self, email: str, password: str):
        self.fill_element(self.login_email_input, email)
        self.fill_element(self.login_password_input, password)
        self.click_element(self.login_button)