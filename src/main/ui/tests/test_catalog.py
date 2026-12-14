from playwright.sync_api import expect

from src.main.ui.pages.catalog_page import CatalogPage
from src.main.ui.steps.catalog_steps import CatalogSteps


def test_catalog_count_product(auth_page):
        expect(auth_page).to_have_url(CatalogPage.URL)

        catalog_steps = CatalogSteps(auth_page)
        count_products = catalog_steps.get_products_count()
        assert count_products == 6

def test_sorted_by_name_a_z(auth_page):
        expect(auth_page).to_have_url(CatalogPage.URL)

        catalog_steps = CatalogSteps(auth_page)

        names= catalog_steps.sort_items("az").get_product_names()

        assert names == sorted(names)

def test_sorted_by_name_z_a(auth_page):
        expect(auth_page).to_have_url(CatalogPage.URL)

        catalog_steps = CatalogSteps(auth_page)

        names= catalog_steps.sort_items("za").get_product_names()

        assert names == sorted(names, reverse=True)


def test_sort_by_price_low_high(auth_page):
        expect(auth_page).to_have_url(CatalogPage.URL)

        catalog_steps = CatalogSteps(auth_page)

        prices = catalog_steps.sort_items("lohi").get_product_prices()

        assert prices == sorted(prices)


def test_sort_by_price_high_low(auth_page):
        expect(auth_page).to_have_url(CatalogPage.URL)

        catalog_steps = CatalogSteps(auth_page)

        prices = catalog_steps.sort_items("hilo").get_product_prices()

        assert prices == sorted(prices, reverse=True)


def test_add_to_cart(auth_page):
        expect(auth_page).to_have_url(CatalogPage.URL)

        catalog_steps = CatalogSteps(auth_page)

        button = catalog_steps.add_to_cart("Sauce Labs Bike Light")

        expect(button).to_have_text("Remove")

        expect(catalog_steps.cart_badge()).to_have_text("1")


def test_add_to_cart_and_remove(auth_page):
        expect(auth_page).to_have_url(CatalogPage.URL)

        catalog_steps = CatalogSteps(auth_page)
        button = catalog_steps.add_to_cart("Sauce Labs Onesie")

        expect(button).to_have_text("Remove")
        expect(catalog_steps.cart_badge()).to_have_text("1")

        catalog_steps.remove_from_cart("Sauce Labs Onesie")
        # Проверяем, что красный кружок с цифрой скрыт (отсутствует на странице)
        expect(catalog_steps.cart_badge()).to_be_hidden()


def test_product_details_jacket(auth_page):
        expect(auth_page).to_have_url(CatalogPage.URL)

        catalog_steps = CatalogSteps(auth_page)

        name, price, detail_name, detail_price = catalog_steps.open_product_details("Sauce Labs Onesie")

        assert detail_name == name
        assert detail_price == price


def test_product_details_jacket_2(auth_page):
        expect(auth_page).to_have_url(CatalogPage.URL)

        catalog_steps = CatalogSteps(auth_page)

        name, price, detail_name, detail_price = catalog_steps.open_product_details("Sauce Labs Fleece Jacket")

        assert detail_name == name
        assert detail_price == price

