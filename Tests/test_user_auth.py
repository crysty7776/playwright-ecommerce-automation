import time
import os
import pytest
from Pages.login_page import LoginPage
from Pages.home_page import HomePage
from playwright.sync_api import Page, expect
from Pages.register_page import RegisterPage

TEST_PASSWORD = os.getenv("TEST_USER_PASSWORD", "SuperPassword123!")

# Partea de cod care adauga data pt sign in
@pytest.mark.regression
def test_user_signup_flow(page: Page):
    home_page = HomePage(page)
    login_page = LoginPage(page)
    register_page = RegisterPage(page)
    email_unic = f"George.qa.{int(time.time())}@test.com"
    home_page.accept_cookies()
    home_page.navigate_to_login()
    login_page.fill_signup_form("George P.", email_unic)
    expect(page.locator("b").filter(has_text="Enter Account Information")).to_be_visible()
    register_page.fill_account_details(
        password=TEST_PASSWORD,
        fname="George",
        lname="test",
        address="Strada Testului 123",
        country="United States",
        state="California",
        city="Los Angeles",
        zipcode="90001",
        mobile="0712345678"
    )
    expect(page.locator("b").filter(has_text="Account Created!")).to_be_visible()
@pytest.mark.parametrize(
    "email, password",
    [
        ("georgetest613613@gmail.com", "ParolaGresita123!"),
        ("nu_exista_contul@gmail.com", "Test56133!"),
        ("random_user@test.com", "123456"),
    ],
    ids=[
        "parola_gresita",
        "email_inexistent",
        "ambele_invalide",
    ]
)

@pytest.mark.regression
def test_login_with_incorrect_credentials(page: Page, email: str, password: str):
    login_page = LoginPage(page)

    page.locator("a[href='/login']").click()
    login_page.login(email, password)

    expect(page.locator(login_page.login_error_message)).to_be_visible()

@pytest.mark.smoke
def test_register_with_existing_email(page: Page):
    page.get_by_role("link", name="Signup / Login").click()

    login_page = LoginPage(page)
    login_page.fill_signup_form("Test613613", "georgetest613613@gmail.com")

    expect(page.locator(login_page.signup_error_message)).to_be_visible()

@pytest.mark.regression
def test_register_and_delete_account(page: Page):
    login_page = LoginPage(page)
    register_page = RegisterPage(page)

    #Aici genereaza un email generat din timestamp pentru a fi unic la fiecare rulare a testului
    unique_email = f"test_{int(time.time())}@gmail.com"
    password = TEST_PASSWORD

    # Pasul 1: Mergem la Signup și pornim înregistrarea
    page.locator("a[href='/login']").click()
    login_page.fill_signup_form("TestUser", unique_email)

    
    register_page.fill_account_details(
        password=password,
        fname="Test6131",
        lname="test5136136",
        address="Test67123761361",
        country="United States",
        state="testte",
        city="st",
        zipcode="12345",
        mobile="0712345678"
    )
    expect(page.locator(register_page.account_created_heading)).to_be_visible()
    register_page.click_continue()

    
    register_page.delete_account()
    expect(page.locator(register_page.account_deleted_heading)).to_be_visible()
    register_page.click_continue()

    
    page.locator("a[href='/login']").click()
    login_page.login(unique_email, password)
    expect(page.get_by_text("Your email or password is incorrect!")).to_be_visible()