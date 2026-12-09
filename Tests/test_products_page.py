import sys
import re
import pytest
from pytest_playwright.pytest_playwright import page
from Pages.product_details_page import ProductDetailsPage
from playwright.sync_api import Page, expect
from Pages.products_page import ProductsPage


@pytest.mark.smoke
def test_search_product(page: Page):
    products_page = ProductsPage(page)
    products_page.open_products()
    products_page.search_product("blue")

    expect(page.locator(products_page.page_title)).to_have_text("Searched Products")

    titles = page.locator(products_page.product_titles).all_inner_texts()
    assert len(titles) > 0, "Nu a fost găsit niciun produs!"
    for title in titles:
        assert "blue" in title.lower(), f"Produsul '{title}' nu conține 'blue'"

@pytest.mark.smoke
def test_filter_by_category(page: Page):
    products_page = ProductsPage(page)
    products_page.open_products()
    products_page.filter_by_category("Men", "Tshirts")

    expect(page.locator(products_page.page_title)).to_have_text("Men - Tshirts Products")
    
@pytest.mark.smoke
def test_filter_by_brand(page: Page):
    products_page = ProductsPage(page)
    products_page.open_products()
    products_page.filter_by_brand("Polo")

    expect(page.locator(products_page.page_title)).to_have_text("Brand - Polo Products")
    
@pytest.mark.regression
def test_verify_product_details(page: Page):
    products_page = ProductsPage(page)
    details_page = ProductDetailsPage(page)


    products_page.open_products()
    expect(page.locator(products_page.page_title)).to_have_text("All Products")

    # Aici da view product la primu produs (0)
    products_page.view_product_by_index(0)
    expect(page).to_have_url(re.compile(r".*/product_details/1"))

    # Aici verifica image, add to cart 
    expect(page.locator(details_page.details_container)).to_be_visible()
    expect(page.locator(details_page.product_image)).to_be_visible()
    expect(page.locator(details_page.add_to_cart_button)).to_be_visible()

    # Cod verificare categorie
    expect(page.locator(details_page.product_name)).to_be_visible()
    expect(page.locator(details_page.product_category)).to_be_visible()
    expect(page.locator(details_page.product_price)).to_be_visible()
    expect(page.locator(details_page.product_availability)).to_be_visible()
    expect(page.locator(details_page.product_condition)).to_be_visible()
    expect(page.locator(details_page.product_brand)).to_be_visible()
    expect(page.locator(details_page.write_review_tab)).to_be_visible()

@pytest.mark.regression
@pytest.mark.skipif(sys.platform != "win32", reason="Visual baseline captured on Windows")
def test_product_details_visual(page: Page, assert_snapshot):
    products_page = ProductsPage(page)
    products_page.open_products()
    products_page.view_product_by_index(0)

    # Codul pentru comparat ss
    page.wait_for_function(
        """() => {
            const img = document.querySelector('.view-product img');
            return img && img.complete && img.naturalWidth > 0;
        }"""
    )

    product_section = page.locator(".product-details")
    assert_snapshot(product_section.screenshot(), threshold=0.2)