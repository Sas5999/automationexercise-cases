from __future__ import annotations

import re
from pathlib import Path

import allure
from playwright.sync_api import Page, expect

from pages.account_created import AccountCreatedPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.dashboard_page import DashboardPage
from pages.delete_account_page import DeleteAccountPage
from pages.homepage import Homepage
from pages.login_page import LoginPage
from pages.payment_page import PaymentPage
from pages.product_details_page import ProductDetialsPage
from pages.products_page import ProductsPage
from pages.signup_page import SignupPage
from pages.signup_page_two import SignupPageTwo
from utils.helpers import project_root


def register_user(page: Page, user: dict) -> DashboardPage:
    with allure.step("Register a new user account"):
        homepage = Homepage(page)
        if not page.url.endswith("/login"):
            homepage.verify_home_page_loaded()
            homepage.open_login_page()

        signup_page = SignupPage(page)
        expect(signup_page.heading_text).to_be_visible()

        signup_page_two = signup_page.signup_user(user)
        expect(signup_page_two.singup_form_heading).to_be_visible()
        signup_page_two.fill_signup_form(user)

        account_created_page = signup_page_two.submit()
        expect(account_created_page.account_created_heading).to_be_visible()

        dashboard_page = account_created_page.continue_to_dashboard()
        dashboard_page.verify_logged_in()
        return dashboard_page


def login_user(page: Page, user: dict) -> DashboardPage:
    with allure.step("Log in with an existing account"):
        homepage = Homepage(page)
        if not page.url.endswith("/login"):
            homepage.open_login_page()
        login_page = LoginPage(page)
        expect(login_page.login_page_heading).to_be_visible()
        dashboard_page = login_page.login_user(user["email"], user["password"])
        dashboard_page.verify_logged_in()
        return dashboard_page


def delete_logged_in_account(page: Page) -> None:
    with allure.step("Delete the currently logged-in account"):
        dashboard_page = DashboardPage(page)
        if dashboard_page.delete_account_button.is_visible(timeout=3_000):
            delete_page = dashboard_page.delete_account()
            expect(delete_page.account_deleted_heading).to_be_visible()
            delete_page.continue_after_deletion()


def add_first_product_and_open_cart(page: Page) -> CartPage:
    with allure.step("Add the first product to cart and open the cart"):
        homepage = Homepage(page)
        homepage.add_featured_product_to_cart(1)
        page.get_by_role("link", name="View Cart").click()
        cart_page = CartPage(page)
        cart_page.verify_cart_visible()
        return cart_page


def add_first_two_products_and_open_cart(page: Page) -> CartPage:
    with allure.step("Add the first two products and open the cart"):
        homepage = Homepage(page)
        homepage.open_products_page()
        products_page = ProductsPage(page)
        products_page.verify_products_page_loaded()
        products_page.add_first_two_products_to_cart()
        products_page.click_view_cart()
        cart_page = CartPage(page)
        cart_page.verify_cart_visible()
        return cart_page


def open_first_product_details(page: Page) -> ProductDetialsPage:
    with allure.step("Open the first product details page"):
        homepage = Homepage(page)
        homepage.open_products_page()
        products_page = ProductsPage(page)
        products_page.verify_products_page_loaded()
        details_page = products_page.open_first_product_details()
        expect(details_page.first_product_name).to_be_visible()
        return details_page


def complete_checkout(page: Page, checkout_data: dict) -> PaymentPage:
    with allure.step("Complete checkout until the payment screen"):
        checkout_page = CheckoutPage(page)
        checkout_page.verify_ready_for_order()
        payment_page = checkout_page.add_comment_and_place_order(checkout_data["comment"])
        payment_page.fill_payment_details(checkout_data["payment"])
        payment_page.pay_and_confirm_order()
        expect(payment_page.order_success_text).to_be_visible()
        return payment_page


def verify_address_details(checkout_page: CheckoutPage, user: dict) -> None:
    with allure.step("Verify delivery and billing address details"):
        for locator in (checkout_page.delivery_address, checkout_page.billing_address):
            expect(locator).to_contain_text(user["first_name"])
            expect(locator).to_contain_text(user["last_name"])
            expect(locator).to_contain_text(user["address1"])
            expect(locator).to_contain_text(user["address2"])
            expect(locator).to_contain_text(user["state"])
            expect(locator).to_contain_text(user["city"])
            expect(locator).to_contain_text(user["zipcode"])
            expect(locator).to_contain_text(user["mobile"])


def verify_category_heading(page: Page, group_name: str, subcategory_name: str) -> None:
    heading = page.get_by_text(
        re.compile(rf"{re.escape(group_name)}\s*-\s*{re.escape(subcategory_name)}\s+products", re.I)
    )
    expect(heading).to_be_visible()


def verify_brand_heading(page: Page, brand_name: str) -> None:
    heading = page.get_by_text(re.compile(rf"brand\s*-\s*{re.escape(brand_name)}\s+products", re.I))
    expect(heading).to_be_visible()


def sample_upload_path() -> str:
    return str(project_root() / "data" / "sample_upload.txt")
