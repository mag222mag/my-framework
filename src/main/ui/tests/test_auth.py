from playwright.sync_api import expect
from src.main.ui.pages.catalog_page import CatalogPage
from src.main.ui.pages.login_page import LoginPage
from src.main.ui.steps.catalog_steps import CatalogSteps
from src.main.ui.steps.login_steps import LoginSteps


def test_auth_logout_standard_user(page):
    # Авторизация
    steps = LoginSteps(page)
    steps.open_login_page().login("standard_user", "secret_sauce")
    expect(page).to_have_url(CatalogPage.URL)

    # Логаут
    catalog_steps = CatalogSteps(page)
    catalog_steps.logout()


def test_auth_logout_visual_user(page):
    # Авторизация
    steps = LoginSteps(page)
    steps.open_login_page().login("visual_user", "secret_sauce")
    expect(page).to_have_url(CatalogPage.URL)

    # Логаут
    catalog_steps = CatalogSteps(page)
    catalog_steps.logout()


def test_auth_logout_locked_out_user(page):
    # Авторизация
    steps = LoginSteps(page)
    steps.open_login_page().login("locked_out_user", "secret_sauce")

    assert page.url == LoginPage.URL

    error_text = steps.get_error_text()
    assert "locked out" in error_text
