from __future__ import annotations

import allure
import pytest
from playwright.sync_api import Page, expect

from pages.cart_page import CartPage
from pages.homepage import Homepage
from pages.product_details_page import ProductDetialsPage
from pages.products_page import ProductsPage


@allure.feature("Products")
@allure.story("Test Case 8")
@allure.title("Test Case 8: Verify All Products and product detail page")
@pytest.mark.ui
@pytest.mark.products
def test_product_details(page: Page):
    homepage = Homepage(page)
    homepage.verify_home_page_loaded()
    products_page = homepage.open_products_page()
    products_page.verify_products_page_loaded()

    product_details_page = products_page.open_first_product_details()
    product_details_page.verify_product_details()


@allure.feature("Products")
@allure.story("Test Case 9")
@allure.title("Test Case 9: Search Product")
@pytest.mark.ui
@pytest.mark.products
def test_search_product(page: Page, checkout_data: dict):
    homepage = Homepage(page)
    homepage.verify_home_page_loaded()
    products_page = homepage.open_products_page()
    products_page.verify_products_page_loaded()

    products_page.search_product_by_name(checkout_data["search_term"])
    expect(products_page.searched_product).to_be_visible()
    expect(page.get_by_text(checkout_data["search_term"]).first).to_be_visible()


@allure.feature("Cart")
@allure.story("Test Case 12")
@allure.title("Test Case 12: Add Products in Cart")
@pytest.mark.ui
@pytest.mark.cart
def test_add_multiple_products_to_cart(page: Page):
    homepage = Homepage(page)
    homepage.verify_home_page_loaded()
    products_page = homepage.open_products_page()
    products_page.verify_products_page_loaded()

    products_page.add_first_two_products_to_cart()
    products_page.click_view_cart()

    cart_page = CartPage(page)
    cart_page.verify_cart_visible()
    expect(cart_page.product_name(1)).to_contain_text("Blue Top")
    expect(cart_page.product_name(2)).to_contain_text("Men Tshirt")
    expect(cart_page.product_quantity(1)).to_contain_text("1")
    expect(cart_page.product_quantity(2)).to_contain_text("1")


@allure.feature("Cart")
@allure.story("Test Case 13")
@allure.title("Test Case 13: Verify Product quantity in Cart")
@pytest.mark.ui
@pytest.mark.cart
def test_add_quantity_of_product(page: Page):
    homepage = Homepage(page)
    homepage.verify_home_page_loaded()
    homepage.view_first_product_button.click()

    product_details_page = ProductDetialsPage(page)
    product_details_page.add_quanity("4")
    product_details_page.add_to_cart_button.click()
    page.get_by_role("link", name="View Cart").click()

    cart_page = CartPage(page)
    expect(cart_page.product_quantity(1)).to_contain_text("4")
