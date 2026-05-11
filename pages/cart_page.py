from __future__ import annotations

import re

from playwright.sync_api import Locator, expect

from pages.base_page import BasePage


class CartPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.cart_heading = page.get_by_text("Shopping Cart")
        self.cart_subscription_field = page.locator("#susbscribe_email")
        self.cart_subcribe_button = page.locator("#subscribe")
        self.product_rows = page.locator("tr[id^='product-']")
        self.proceed_to_checkout_button = page.get_by_text("Proceed To Checkout")
        self.register_login_button = page.get_by_role("link", name="Register / Login")
        self.empty_cart_message = page.get_by_text(re.compile(r"Cart is empty", re.I))

    def verify_cart_visible(self) -> None:
        expect(self.cart_heading).to_be_visible()

    def product_row(self, product_id: int) -> Locator:
        return self.page.locator(f"tr#product-{product_id}")

    def product_name(self, product_id: int) -> Locator:
        return self.product_row(product_id).locator(".cart_description a")

    def product_quantity(self, product_id: int) -> Locator:
        return self.product_row(product_id).locator(".cart_quantity button")

    def remove_product(self, product_id: int) -> None:
        self.product_row(product_id).locator(".cart_quantity_delete").click()

    def proceed_to_checkout(self) -> None:
        self.proceed_to_checkout_button.click()

    def open_login_from_checkout_modal(self) -> None:
        self.register_login_button.click()

