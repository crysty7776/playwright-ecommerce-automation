import pytest
from Pages.product_details_page import ProductDetailsPage
from playwright.sync_api import Page, expect
from Pages.products_page import ProductsPage
from Pages.cart_page import CartPage
from playwright.sync_api import Page, expect
@pytest.mark.regression

def test_add_multiple_products_to_cart(page: Page):
    products_page = ProductsPage(page)
    cart_page = CartPage(page)

    products_page.open_products()

    products_page.add_product_to_cart_by_index(0)
    products_page.click_continue_shopping()

    products_page.add_product_to_cart_by_index(1)
    products_page.click_continue_shopping()
    products_page.open_cart()

    expect(page.locator(cart_page.cart_rows)).to_have_count(2)

    totals = cart_page.get_product_totals()
    assert len(totals) == 2
    # Aici verifica ca produsele au pret mai mare de 0 si pica daca totusi is 0
    assert all(price > 0 for price in totals), f"Pret gresit: {totals}"

@pytest.mark.xfail(reason="Known bug: site accepts negative quantity")
def test_add_negative_quantity_to_cart(page: Page):
    products_page = ProductsPage(page)
    details_page = ProductDetailsPage(page)
    cart_page = CartPage(page)

    products_page.open_products()
    products_page.view_product_by_index(4)
    details_page.add_to_cart_with_quantity("-5")
    products_page.open_cart()

    totals = cart_page.get_product_totals()
    assert len(totals) == 0, f"Bug: Cantitate Negativa: {totals}"
    
def test_remove_product_from_cart(page: Page):
    products_page = ProductsPage(page)
    details_page = ProductDetailsPage(page)
    cart_page = CartPage(page)

    
    products_page.open_products()
    products_page.view_product_by_index(2)
    details_page.add_to_cart_with_quantity("4")
    products_page.open_cart()

    #Aici verifica ca produsul ii in cos inainte sa l stearga
    expect(page.locator(cart_page.delete_product_buttons)).to_have_count(1)

    
    cart_page.remove_product_by_index(0)
    expect(page.locator(cart_page.empty_cart_message)).to_be_visible(timeout=10000)