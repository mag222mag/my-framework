from playwright.sync_api import expect
from src.main.ui.pages.basket_page import BasketPage
from src.main.ui.pages.catalog_page import CatalogPage
from src.main.ui.pages.checkout_page_one import CheckoutPageOne
from src.main.ui.pages.checkout_page_two import CheckoutPageTwo
from src.main.ui.steps.basket_steps import BasketSteps
from src.main.ui.steps.catalog_steps import CatalogSteps
from src.main.ui.steps.checkout_steps import CheckoutSteps


def test_checkout_cart(auth_page):
        expect(auth_page).to_have_url(CatalogPage.URL)

        catalog_steps = CatalogSteps(auth_page)
        catalog_steps.add_to_cart("Sauce Labs Bolt T-Shirt")
        catalog_steps.add_to_cart("Sauce Labs Fleece Jacket")
        catalog_steps.open_cart()

        basket_steps = BasketSteps(auth_page)

        item_names = basket_steps.get_all_cart_items()

        assert "Sauce Labs Bolt T-Shirt" in item_names
        assert "Sauce Labs Fleece Jacket" in item_names

        price_sum = basket_steps.get_sum_all_price_item_from_cart()

        basket_steps.open_checkout()

        expect(auth_page).to_have_url(CheckoutPageOne.URL)

        checkout_steps = CheckoutSteps(auth_page)
        checkout_steps.enter_checkout("Max", "Maximov", "max@mail.com")

        expect(auth_page).to_have_url(CheckoutPageTwo.URL)

        checkout_steps = CheckoutSteps(auth_page)

        item_total = checkout_steps.get_item_total_price_from_checkout()

        assert item_total == price_sum

        tax = checkout_steps.get_sum_tax_price_from_checkout()

        final_sum_price = tax + item_total

        total = checkout_steps.get_sum_total_price_from_checkout()

        assert total == final_sum_price

        checkout_steps.click_finish_button()

        expect(auth_page.locator("[data-test='complete-header']")).to_have_text("Thank you for your order!")



def test_invalid_checkout_cart(auth_page):
        expect(auth_page).to_have_url(CatalogPage.URL)

        catalog_steps = CatalogSteps(auth_page)
        catalog_steps.add_to_cart("Sauce Labs Bolt T-Shirt")
        catalog_steps.add_to_cart("Sauce Labs Fleece Jacket")
        catalog_steps.open_cart()

        basket_steps = BasketSteps(auth_page)

        item_names = basket_steps.get_all_cart_items()

        assert "Sauce Labs Bolt T-Shirt" in item_names
        assert "Sauce Labs Fleece Jacket" in item_names

        basket_steps.open_checkout()

        expect(auth_page).to_have_url(CheckoutPageOne.URL)

        checkout_steps = CheckoutSteps(auth_page)
        checkout_steps.enter_checkout("Max", "", "max@mail.com")

        assert "Error: Last Name is required" in checkout_steps.get_error_text()




