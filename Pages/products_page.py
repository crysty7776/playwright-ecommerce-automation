from Pages.base_page import BasePage
#Identificarea elementelor pt pagina de produse
class ProductsPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.view_product_links = "a[href^='/product_details/']"
        self.products_nav_link = "a[href='/products']"
        self.page_title = ".title.text-center"
        self.search_input = "#search_product"
        self.search_button = "#submit_search"
        self.product_titles = ".productinfo p"
        self.add_to_cart_buttons = ".productinfo a.add-to-cart"
        self.continue_shopping_button = "button.close-modal"
        self.cart_nav_link = "header a[href='/view_cart']"

    def open_products(self):
        self.click_element(self.products_nav_link)
        self.page.wait_for_url("**/products", wait_until="load")
#Aici asteapta pt keyword ul necesar in pagina de search
    def search_product(self, keyword: str):
        self.fill_element(self.search_input, keyword)
        self.click_element(self.search_button)
#Aici slecteaza categoria in functie de ce ii dai in test
    def filter_by_category(self, category: str, subcategory: str):
        self.page.locator(f"a[href='#{category}']").click()
        self.page.locator(f"#{category} a", has_text=subcategory).click()
#Aici slecteaza brandul in functie de test
    def filter_by_brand(self, brand_name: str):
        self.page.locator(".brands-name a", has_text=brand_name).click()
#Aici pune produsul declarat in test_cart sau products
    def add_product_to_cart_by_index(self, index: int):
        self.page.wait_for_load_state("load")
        self.page.locator(self.add_to_cart_buttons).nth(index).click()

    def click_continue_shopping(self):
        self.click_element(self.continue_shopping_button)

    def open_cart(self):
        self.click_element(self.cart_nav_link)
#Asta ii pt view product, doar da click   
    def view_product_by_index(self, index: int = 0):
        self.page.locator(self.view_product_links).nth(index).click()