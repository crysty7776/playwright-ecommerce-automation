import re
import time
from playwright.sync_api import Page, Playwright
import pytest

AD_DOMAINS = re.compile(
    r"(doubleclick\.net|googlesyndication\.com|googleadservices\.com|adservice\.google\.com)"
)

def handle_consent(page: Page):
    consent_btn = page.get_by_role("button", name="Consent")
    try:
        consent_btn.wait_for(state="visible", timeout=1500)
        consent_btn.click()
    except Exception:
        pass

@pytest.fixture(scope="function", autouse=True)

def setup_teardown(request: pytest.FixtureRequest):
    # Nu porni browserul pentru testele care nu folosesc page
    if "page" not in request.fixturenames:
        yield
        return

    page: Page = request.getfixturevalue("page")
    page.route(AD_DOMAINS, lambda route: route.abort())
    page.set_viewport_size({"width": 1920, "height": 1080})
    page.goto("https://automationexercise.com/")
    handle_consent(page)
    yield page


@pytest.fixture
def temp_user(playwright: Playwright):
    #Ofera datele pt un cont 
    user_data = {
        "name": "Auto Tester",
        "email": f"hybrid_{int(time.time())}@gmail.com",
        "password": "Password123!",
        "title": "Mr",
        "birth_date": "10",
        "birth_month": "5",
        "birth_year": "1995",
        "firstname": "Auto",
        "lastname": "Tester",
        "company": "QA Corp",
        "address1": "123 Automation Street",
        "address2": "Apt 4",
        "country": "United States",
        "zipcode": "10001",
        "state": "New York",
        "city": "New York",
        "mobile_number": "0712345678",
    }

    api_context = playwright.request.new_context(base_url="https://automationexercise.com")

    #Trimite ce ii in user_data catre  server si astepata si raspunsul
    create_response = api_context.post("/api/createAccount", form=user_data)
    assert create_response.status == 200
    assert create_response.json()["responseCode"] == 201, f"Eroare creare cont: {create_response.text()}"

    #Aici trimite datele contului catre test 
    yield user_data

    #Sterge contul
    delete_response = api_context.delete(
        "/api/deleteAccount",
        form={"email": user_data["email"], "password": user_data["password"]}
    )
    assert delete_response.status == 200
    assert delete_response.json()["responseCode"] == 200, f"Eroare ștergere cont: {delete_response.text()}"

    api_context.dispose()