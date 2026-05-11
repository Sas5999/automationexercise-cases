from __future__ import annotations

import re

from playwright.sync_api import Download, expect

from pages.base_page import BasePage


class PaymentPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.name_on_card = page.locator("[data-qa='name-on-card']")
        self.card_number = page.locator("[data-qa='card-number']")
        self.cvc = page.locator("[data-qa='cvc']")
        self.expiry_month = page.locator("[data-qa='expiry-month']")
        self.expiry_year = page.locator("[data-qa='expiry-year']")
        self.pay_and_confirm_order_button = page.locator("[data-qa='pay-button']")
        self.order_placed_heading = page.get_by_text("Order Placed!")
        self.order_success_text = page.get_by_text(re.compile(r"Congratulations! Your order has been confirmed!", re.I))
        self.download_invoice_button = page.get_by_role("link", name="Download Invoice")
        self.continue_button = page.locator("[data-qa='continue-button']")

    def fill_payment_details(self, payment_data: dict) -> None:
        self.name_on_card.fill(payment_data["name_on_card"])
        self.card_number.fill(payment_data["card_number"])
        self.cvc.fill(payment_data["cvc"])
        self.expiry_month.fill(payment_data["expiry_month"])
        self.expiry_year.fill(payment_data["expiry_year"])

    def pay_and_confirm_order(self) -> None:
        self.pay_and_confirm_order_button.click()
        expect(self.order_placed_heading).to_be_visible()

    def download_invoice(self) -> Download:
        with self.page.expect_download() as download_info:
            self.download_invoice_button.click()
        return download_info.value
