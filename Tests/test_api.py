import pytest
pytestmark = pytest.mark.api
from playwright.sync_api import Playwright


@pytest.fixture(scope="module")
def api_context(playwright: Playwright):
    context = playwright.request.new_context(base_url="https://automationexercise.com")
    yield context
    context.dispose()


def test_get_all_products_list(api_context):
    response = api_context.get("/api/productsList")
    assert response.status == 200

    body = response.json()
    assert body["responseCode"] == 200
    assert len(body["products"]) > 0

    # Verificăm structura (schema) primului produs
    first_product = body["products"][0]
    for field in ("id", "name", "price", "brand", "category"):
        assert field in first_product


def test_search_product_api(api_context):
    response = api_context.post("/api/searchProduct", form={"search_product": "top"})
    assert response.status == 200

    body = response.json()
    assert body["responseCode"] == 200
    assert len(body["products"]) > 0


def test_search_product_missing_param_returns_400(api_context):
    response = api_context.post("/api/searchProduct")
    assert response.status == 200

    body = response.json()
    assert body["responseCode"] == 400
    assert "missing" in body["message"].lower()


def test_post_to_products_list_not_supported_returns_405(api_context):
    response = api_context.post("/api/productsList")
    assert response.status == 200

    body = response.json()
    assert body["responseCode"] == 405
    assert "not supported" in body["message"].lower()