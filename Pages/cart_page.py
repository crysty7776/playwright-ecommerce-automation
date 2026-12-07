from Pages.base_page import BasePage

class CartPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.cart_rows = "#cart_info_table tbody tr"
        self.product_names = ".cart_description h4 a"
        self.product_prices = ".cart_price p"
        self.product_quantities = ".cart_quantity button"
        self.product_totals = ".cart_total .cart_total_price"
        self.delete_product_buttons = ".cart_quantity_delete"
        self.empty_cart_message = "#empty_cart"
        self.proceed_to_checkout_button = ".check_out"

    def get_product_names(self) -> list[str]:
        return self.page.locator(self.product_names).all_inner_texts()
#Aici identifica si analizeaza preturile din cart si le returneaza ca o lista de numere intregi
    def get_product_totals(self) -> list[int]:
        raw_totals = self.page.locator(self.product_totals).all_inner_texts()
        return [int(text.replace("Rs.", "").strip()) for text in raw_totals]
    def remove_product_by_index(self, index: int = 0):
        self.page.wait_for_load_state("load")
        self.page.locator(self.delete_product_buttons).nth(index).click()
    def proceed_to_checkout(self):
        self.click_element(self.proceed_to_checkout_button)