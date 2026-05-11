from __future__ import annotations

import re

from playwright.sync_api import expect

from pages.base_page import BasePage
from pages.cart_page import CartPage
from pages.contact_us import ContactusPage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


class Homepage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.home_menu = page.locator("a[href='/']").first
        self.signup_button = page.locator("a[href='/login']").first
        self.contact_us_button = page.locator("a[href='/contact_us']").first
        self.test_cases_button = page.locator("a[href='/test_cases']").first
        self.cart_button = page.locator("a[href='/view_cart']").first
        self.product_buttton = page.locator("a[href='/products']").first
        self.subscription_title = page.get_by_text(re.compile(r"subscription", re.I))
        self.subscription_email_field = page.locator("#susbscribe_email")
        self.subscription_button = page.locator("#subscribe")
        self.subscription_success_message = page.get_by_text("You have been successfully subscribed!")
        self.hero_text = page.get_by_text("Full-Fledged practice website for Automation Engineers").first
        self.view_first_product_button = page.locator("a[href='/product_details/1']").first
        self.recommended_items_heading = page.get_by_text(re.compile(r"recommended items", re.I))
        self.scroll_up_arrow = page.locator("#scrollUp")
        self.categories_title = page.get_by_text("Category")

    def get_page_url(self) -> str:
        return self.page.url

    def verify_home_page_loaded(self) -> None:
        expect(self.home_menu).to_be_visible()
        expect(self.hero_text).to_be_visible()

    def open_login_page(self) -> LoginPage:
        self.signup_button.click()
        return LoginPage(self.page)

    def open_contact_us(self) -> ContactusPage:
        self.contact_us_button.click()
        self.page.wait_for_url("**/contact_us")
        self.page.wait_for_load_state("networkidle")
        return ContactusPage(self.page)

    def open_test_cases(self) -> None:
        self.test_cases_button.click()

    def open_cart_page(self) -> CartPage:
        self.cart_button.click()
        return CartPage(self.page)

    def open_products_page(self) -> ProductsPage:
        self.product_buttton.click()
        return ProductsPage(self.page)

    def subscribe_to_newsletter(self, email: str) -> None:
        self.scroll_to_bottom()
        expect(self.subscription_title).to_be_visible()
        self.subscription_email_field.fill(email)
        self.subscription_button.click()

    def add_featured_product_to_cart(self, product_id: int = 1) -> None:
        self.page.locator(f"a[data-product-id='{product_id}']").first.click(force=True)

    def add_recommended_item_to_cart(self) -> None:
        self.scroll_to_bottom()
        expect(self.recommended_items_heading).to_be_visible()
        active_recommended_item = self.page.locator(".recommended_items .active a[data-product-id]").first
        active_recommended_item.evaluate("element => element.click()")

    def scroll_up_using_arrow(self) -> None:
        self.scroll_to_bottom()
        self.scroll_up_arrow.click()

    def scroll_up_without_arrow(self) -> None:
        self.scroll_to_bottom()
        self.scroll_to_top()
