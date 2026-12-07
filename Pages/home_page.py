from Pages.base_page import BasePage
from playwright.sync_api import expect

class HomePage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.login_link = "a[href='/login']"
        self.logo = "img[alt='Website for automation practice']"
        self.consent_button = "button.fc-button.fc-cta-consent"
        
    def accept_cookies(self):
        try:
            self.page.locator(self.consent_button).wait_for(timeout=3000)
            self.click_element(self.consent_button)
        except:
            pass

    def verify_homepage_is_visible(self):
        expect(self.page.locator(self.logo)).to_be_visible()

    def navigate_to_login(self):
        self.click_element(self.login_link)