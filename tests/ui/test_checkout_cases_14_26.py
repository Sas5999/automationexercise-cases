from __future__ import annotations

import re

import allure
import pytest
from playwright.sync_api import Page, expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.dashboard_page import DashboardPage
from pages.homepage import Homepage
from pages.login_page import LoginPage
from pages.product_details_page import ProductDetialsPage
from pages.products_page import ProductsPage
from tests.ui.workflows import (
    complete_checkout,
    delete_logged_in_account,
    login_user,
    register_user,
    verify_address_details,
    verify_brand_heading,
    verify_category_heading,
)


@allure.feature("Checkout")
@allure.story("Test Case 14")
@allure.title("Test Case 14: Place Order - Register while Checkout")
@pytest.mark.ui
@pytest.mark.checkout
@pytest.mark.smoke
def test_place_order_register_while_checkout(page: Page, test_user: dict, checkout_data: dict):
    homepage = Homepage(page)
    homepage.verify_home_page_loaded()
    homepage.add_featured_product_to_cart(1)
    page.get_by_role("link", name="View Cart").click()

    cart_page = CartPage(page)
    cart_page.verify_cart_visible()
    cart_page.proceed_to_checkout()
    cart_page.open_login_from_checkout_modal()

    register_user(page, test_user)
    homepage.open_cart_page()
    cart_page.proceed_to_checkout()
    complete_checkout(page, checkout_data)
    delete_logged_in_account(page)


@allure.feature("Checkout")
@allure.story("Test Case 15")
@allure.title("Test Case 15: Place Order - Register before Checkout")
@pytest.mark.ui
@pytest.mark.checkout
def test_place_order_register_before_checkout(page: Page, test_user: dict, checkout_data: dict):
    register_user(page, test_user)

    homepage = Homepage(page)
    homepage.add_featured_product_to_cart(1)
    page.get_by_role("link", name="View Cart").click()

    cart_page = CartPage(page)
    cart_page.proceed_to_checkout()
    complete_checkout(page, checkout_data)
    delete_logged_in_account(page)


@allure.feature("Checkout")
@allure.story("Test Case 16")
@allure.title("Test Case 16: Place Order - Login before Checkout")
@pytest.mark.ui
@pytest.mark.checkout
def test_place_order_login_before_checkout(page: Page, test_user: dict, checkout_data: dict):
    dashboard_page = register_user(page, test_user)
    dashboard_page.logout_user()
    login_user(page, test_user)

    homepage = Homepage(page)
    homepage.add_featured_product_to_cart(1)
    page.get_by_role("link", name="View Cart").click()

    cart_page = CartPage(page)
    cart_page.proceed_to_checkout()
    complete_checkout(page, checkout_data)
    delete_logged_in_account(page)


@allure.feature("Cart")
@allure.story("Test Case 17")
@allure.title("Test Case 17: Remove Products From Cart")
@pytest.mark.ui
@pytest.mark.cart
def test_remove_products_from_cart(page: Page):
    homepage = Homepage(page)
    homepage.verify_home_page_loaded()
    homepage.add_featured_product_to_cart(1)
    page.get_by_role("link", name="View Cart").click()

    cart_page = CartPage(page)
    cart_page.verify_cart_visible()
    cart_page.remove_product(1)
    expect(cart_page.empty_cart_message).to_be_visible()


@allure.feature("Products")
@allure.story("Test Case 18")
@allure.title("Test Case 18: View Category Products")
@pytest.mark.ui
@pytest.mark.products
def test_view_category_products(page: Page, checkout_data: dict):
    homepage = Homepage(page)
    homepage.verify_home_page_loaded()
    expect(homepage.categories_title).to_be_visible()

    products_page = homepage.open_products_page()
    products_page.open_category(
        checkout_data["category"]["primary_group"],
        checkout_data["category"]["primary_subcategory"],
    )
    verify_category_heading(
        page,
        checkout_data["category"]["primary_group"],
        checkout_data["category"]["primary_subcategory"],
    )

    products_page.open_category(
        checkout_data["category"]["secondary_group"],
        checkout_data["category"]["secondary_subcategory"],
    )
    verify_category_heading(
        page,
        checkout_data["category"]["secondary_group"],
        checkout_data["category"]["secondary_subcategory"],
    )


@allure.feature("Products")
@allure.story("Test Case 19")
@allure.title("Test Case 19: View and Cart Brand Products")
@pytest.mark.ui
@pytest.mark.products
def test_view_and_cart_brand_products(page: Page, checkout_data: dict):
    homepage = Homepage(page)
    homepage.verify_home_page_loaded()
    products_page = homepage.open_products_page()
    expect(products_page.brand_sidebar).to_be_visible()

    products_page.open_brand(checkout_data["brand"]["primary"])
    verify_brand_heading(page, checkout_data["brand"]["primary"])

    homepage.add_featured_product_to_cart(1)
    page.get_by_role("link", name="View Cart").click()
    expect(CartPage(page).product_rows).to_have_count(1)

    homepage.open_products_page()
    products_page.open_brand(checkout_data["brand"]["secondary"])
    verify_brand_heading(page, checkout_data["brand"]["secondary"])


@allure.feature("Products")
@allure.story("Test Case 20")
@allure.title("Test Case 20: Search Products and Verify Cart After Login")
@pytest.mark.ui
@pytest.mark.products
@pytest.mark.checkout
def test_search_products_and_verify_cart_after_login(page: Page, test_user: dict, checkout_data: dict):
    dashboard_page = register_user(page, test_user)
    dashboard_page.logout_user()

    homepage = Homepage(page)
    products_page = homepage.open_products_page()
    products_page.verify_products_page_loaded()
    products_page.search_product_by_name(checkout_data["search_term"])
    expect(products_page.searched_product).to_be_visible()
    products_page.add_product_to_cart_by_id(1)
    products_page.click_view_cart()

    cart_page = CartPage(page)
    expect(cart_page.product_name(1)).to_contain_text(checkout_data["search_term"])

    homepage.open_login_page()
    login_page = LoginPage(page)
    login_page.login_user(test_user["email"], test_user["password"])
    homepage.open_cart_page()
    expect(cart_page.product_name(1)).to_contain_text(checkout_data["search_term"])
    delete_logged_in_account(page)


@allure.feature("Products")
@allure.story("Test Case 21")
@allure.title("Test Case 21: Add review on product")
@pytest.mark.ui
@pytest.mark.products
def test_add_review_on_product(page: Page, checkout_data: dict):
    homepage = Homepage(page)
    homepage.verify_home_page_loaded()
    products_page = homepage.open_products_page()
    products_page.verify_products_page_loaded()
    products_page.open_first_product_details()

    product_details_page = ProductDetialsPage(page)
    expect(product_details_page.write_review_heading).to_be_visible()
    product_details_page.add_review(
        checkout_data["review"]["name"],
        checkout_data["review"]["email"],
        checkout_data["review"]["message"],
    )
    expect(product_details_page.review_success_message).to_be_visible()


@allure.feature("Cart")
@allure.story("Test Case 22")
@allure.title("Test Case 22: Add to cart from Recommended items")
@pytest.mark.ui
@pytest.mark.cart
def test_add_to_cart_from_recommended_items(page: Page):
    homepage = Homepage(page)
    homepage.verify_home_page_loaded()
    homepage.add_recommended_item_to_cart()
    page.get_by_role("link", name="View Cart").click()

    cart_page = CartPage(page)
    expect(cart_page.product_rows).to_have_count(1)


@allure.feature("Checkout")
@allure.story("Test Case 23")
@allure.title("Test Case 23: Verify address details in checkout page")
@pytest.mark.ui
@pytest.mark.checkout
def test_verify_address_details_in_checkout_page(page: Page, test_user: dict):
    register_user(page, test_user)

    homepage = Homepage(page)
    homepage.add_featured_product_to_cart(1)
    page.get_by_role("link", name="View Cart").click()

    cart_page = CartPage(page)
    cart_page.proceed_to_checkout()
    checkout_page = CheckoutPage(page)
    checkout_page.verify_ready_for_order()
    verify_address_details(checkout_page, test_user)
    delete_logged_in_account(page)


@allure.feature("Checkout")
@allure.story("Test Case 24")
@allure.title("Test Case 24: Download Invoice after purchase order")
@pytest.mark.ui
@pytest.mark.checkout
def test_download_invoice_after_purchase_order(page: Page, test_user: dict, checkout_data: dict):
    homepage = Homepage(page)
    homepage.verify_home_page_loaded()
    homepage.add_featured_product_to_cart(1)
    page.get_by_role("link", name="View Cart").click()

    cart_page = CartPage(page)
    cart_page.proceed_to_checkout()
    cart_page.open_login_from_checkout_modal()
    register_user(page, test_user)

    homepage.open_cart_page()
    cart_page.proceed_to_checkout()
    checkout_page = CheckoutPage(page)
    verify_address_details(checkout_page, test_user)
    payment_page = complete_checkout(page, checkout_data)

    download = payment_page.download_invoice()
    expect(payment_page.download_invoice_button).to_be_visible()
    assert download.suggested_filename, "Expected invoice download to provide a filename."

    payment_page.continue_button.click()
    delete_logged_in_account(page)


@allure.feature("Navigation")
@allure.story("Test Case 25")
@allure.title("Test Case 25: Verify Scroll Up using Arrow button and Scroll Down functionality")
@pytest.mark.ui
def test_verify_scroll_up_using_arrow_button(page: Page):
    homepage = Homepage(page)
    homepage.verify_home_page_loaded()
    homepage.scroll_to_bottom()
    expect(homepage.subscription_title).to_be_visible()
    homepage.scroll_up_using_arrow()
    expect(homepage.hero_text).to_be_visible()


@allure.feature("Navigation")
@allure.story("Test Case 26")
@allure.title("Test Case 26: Verify Scroll Up without Arrow button and Scroll Down functionality")
@pytest.mark.ui
def test_verify_scroll_up_without_arrow_button(page: Page):
    homepage = Homepage(page)
    homepage.verify_home_page_loaded()
    homepage.scroll_to_bottom()
    expect(homepage.subscription_title).to_be_visible()
    homepage.scroll_up_without_arrow()
    expect(homepage.hero_text).to_be_visible()
