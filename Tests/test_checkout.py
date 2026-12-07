import pytest
from playwright.sync_api import Page, expect
from Pages.login_page import LoginPage
from Pages.products_page import ProductsPage
from Pages.cart_page import CartPage
from Pages.checkout_page import CheckoutPage

@pytest.mark.smoke
def test_complete_checkout_flow(page: Page, temp_user):
    login_page = LoginPage(page)
    products_page = ProductsPage(page)
    cart_page = CartPage(page)
    checkout_page = CheckoutPage(page)

    # Pasul 1: Login în UI cu contul abia creat prin API
    page.locator("a[href='/login']").click()
    login_page.login(temp_user["email"], temp_user["password"])

    # Pasul 2: Adăugăm primul produs în coș și mergem la Checkout
    products_page.open_products()
    products_page.add_product_to_cart_by_index(0)
    products_page.click_continue_shopping()
    products_page.open_cart()
    cart_page.proceed_to_checkout()

    # Pasul 3: Verificăm dinamic adresele cu datele user-ului creat
    full_name = f"{temp_user['firstname']} {temp_user['lastname']}"
    expect(page.locator(checkout_page.delivery_address)).to_contain_text(full_name)
    expect(page.locator(checkout_page.delivery_address)).to_contain_text(temp_user["country"])
    expect(page.locator(checkout_page.billing_address)).to_contain_text(full_name)
    expect(page.locator(checkout_page.billing_address)).to_contain_text(temp_user["country"])

    # Pasul 4: Lăsăm comentariu și plasăm comanda
    checkout_page.enter_comment_and_place_order("Comanda test hibrid API+UI")

    # Pasul 5: Completăm datele cardului și confirmăm plata
    checkout_page.fill_payment_and_confirm(
        name=full_name,
        card_number="4111111111111111",
        cvc="421",
        month="12",
        year="2028"
    )

    # Pasul 6: Verificăm confirmarea finală
    expect(page.locator(checkout_page.order_placed_heading)).to_be_visible()