from __future__ import annotations

from playwright.sync_api import expect

from pages.base_page import BasePage
from pages.payment_page import PaymentPage


class CheckoutPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.address_details_heading = page.get_by_text("Address Details")
        self.review_order_heading = page.get_by_text("Review Your Order")
        self.delivery_address = page.locator("#address_delivery")
        self.billing_address = page.locator("#address_invoice")
        self.comment_text_area = page.locator("textarea[name='message']")
        self.place_order_button = page.locator("a[href='/payment']")

    def verify_ready_for_order(self) -> None:
        expect(self.address_details_heading).to_be_visible()
        expect(self.review_order_heading).to_be_visible()

    def add_comment_and_place_order(self, comment: str) -> PaymentPage:
        self.comment_text_area.fill(comment)
        self.place_order_button.click()
        return PaymentPage(self.page)

