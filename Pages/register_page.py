from Pages.base_page import BasePage

#Aici ii partea de cod care identifica elementele din browser si la catalogheaza
class RegisterPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        #Aici ii partea pentru create unique account si delete account
        self.account_created_heading = "h2[data-qa='account-created']"
        self.continue_button = "a[data-qa='continue-button']"
        self.delete_account_link = "a[href='/delete_account']"
        self.account_deleted_heading = "h2[data-qa='account-deleted']"
        #se termina
        self.gender_mr_radio = "#id_gender1" 
        self.password_input = "#password"
        self.days_dropdown = "#days"
        self.months_dropdown = "#months"
        self.years_dropdown = "#years"
        self.first_name_input = "#first_name"
        self.last_name_input = "#last_name"
        self.address_input = "#address1"
        self.country_dropdown = "#country"
        self.state_input = "#state"
        self.city_input = "#city"
        self.zipcode_input = "#zipcode"
        self.mobile_input = "#mobile_number"
        self.create_account_button = "button[data-qa='create-account']"
#Iar aici ii spune ce poate sa puna in acele fields
    def fill_account_details(self, password, fname, lname, address, country, state, city, zipcode, mobile):
        self.click_element(self.gender_mr_radio)
        
        self.fill_element(self.password_input, password)
        
        self.page.locator(self.days_dropdown).select_option("19")
        self.page.locator(self.months_dropdown).select_option("2")
        self.page.locator(self.years_dropdown).select_option("2004")
        
        self.fill_element(self.first_name_input, fname)
        self.fill_element(self.last_name_input, lname)
        self.fill_element(self.address_input, address)
        
        self.page.locator(self.country_dropdown).select_option(country)
        
        self.fill_element(self.state_input, state)
        self.fill_element(self.city_input, city)
        self.fill_element(self.zipcode_input, zipcode)
        self.fill_element(self.mobile_input, mobile)
        self.click_element(self.create_account_button)
    def click_continue(self):
        self.click_element(self.continue_button)

    def delete_account(self):
        self.click_element(self.delete_account_link)