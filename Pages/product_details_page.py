from Pages.base_page import BasePage

class ProductDetailsPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.details_container = ".product-information"
        self.product_image = ".view-product img"
        self.product_name = ".product-information h2"
        self.product_category = ".product-information p:has-text('Category:')"
        self.product_price = ".product-information span span"
        self.product_availability = ".product-information p:has-text('Availability:')"
        self.product_condition = ".product-information p:has-text('Condition:')"
        self.product_brand = ".product-information p:has-text('Brand:')"
        self.add_to_cart_button = "button.cart"
        self.write_review_tab = "a[href='#reviews']"
        self.quantity_input = "#quantity"
        self.continue_shopping_button = "button.close-modal"
    def add_to_cart_with_quantity(self, quantity: str):
        self.fill_element(self.quantity_input, quantity)
        self.click_element(self.add_to_cart_button)
        try:
            self.page.locator(self.continue_shopping_button).wait_for(state="visible", timeout=3000)
            self.click_element(self.continue_shopping_button)
        except Exception:
            pass