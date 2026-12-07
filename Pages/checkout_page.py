from Pages.base_page import BasePage

class CheckoutPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        #(/checkout)
        self.delivery_address = "#address_delivery"
        self.billing_address = "#address_invoice"
        self.comment_textarea = "textarea[name='message']"
        self.place_order_button = "a[href='/payment']"

        #(/payment)
        self.name_on_card_input = "input[name='name_on_card']"
        self.card_number_input = "input[name='card_number']"
        self.cvc_input = "input[name='cvc']"
        self.expiry_month_input = "input[name='expiry_month']"
        self.expiry_year_input = "input[name='expiry_year']"
        self.pay_button = "button[data-qa='pay-button']"

        #(/payment_done)
        self.order_placed_heading = "h2[data-qa='order-placed']"

    def enter_comment_and_place_order(self, comment: str):
        self.fill_element(self.comment_textarea, comment)
        self.click_element(self.place_order_button)

    def fill_payment_and_confirm(self, name: str, card_number: str, cvc: str, month: str, year: str):
        self.fill_element(self.name_on_card_input, name)
        self.fill_element(self.card_number_input, card_number)
        self.fill_element(self.cvc_input, cvc)
        self.fill_element(self.expiry_month_input, month)
        self.fill_element(self.expiry_year_input, year)
        self.click_element(self.pay_button)