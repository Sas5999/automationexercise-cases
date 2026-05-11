from __future__ import annotations

from playwright.sync_api import expect

from pages.base_page import BasePage


class ProductDetialsPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.first_product_name = page.get_by_text("Blue Top")
        self.first_prodcut_category = page.get_by_text("Category: Women > Tops")
        self.first_prodcut_price = page.get_by_text("Rs. 500")
        self.first_prodcut_availability = page.get_by_text("Availability: In Stock")
        self.first_prodcut_condition = page.get_by_text("Condition: New")
        self.first_prodcut_brand = page.get_by_text("Brand: Polo")
        self.add_quanity_field = page.locator("#quantity")
        self.add_to_cart_button = page.get_by_role("button", name="Add to cart")
        self.write_review_heading = page.get_by_text("Write Your Review")
        self.review_name = page.locator("#name")
        self.review_email = page.locator("#email")
        self.review_message = page.locator("#review")
        self.review_submit_button = page.get_by_role("button", name="Submit")
        self.review_success_message = page.get_by_text("Thank you for your review.")

    def verify_product_details(self) -> None:
        expect(self.first_product_name).to_be_visible()
        expect(self.first_prodcut_category).to_be_visible()
        expect(self.first_prodcut_price).to_be_visible()
        expect(self.first_prodcut_availability).to_be_visible()
        expect(self.first_prodcut_condition).to_be_visible()
        expect(self.first_prodcut_brand).to_be_visible()

    def add_quanity(self, quantity: str) -> None:
        self.add_quanity_field.fill(quantity)

    def add_review(self, name: str, email: str, review: str) -> None:
        self.review_name.fill(name)
        self.review_email.fill(email)
        self.review_message.fill(review)
        self.review_submit_button.click()

