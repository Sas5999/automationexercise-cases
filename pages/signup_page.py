from __future__ import annotations

from pages.base_page import BasePage
from pages.signup_page_two import SignupPageTwo


class SignupPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.heading_text = page.get_by_text("New User Signup!")
        self.name_field = page.locator("[data-qa='signup-name']")
        self.email_field = page.locator("[data-qa='signup-email']")
        self.signup_button = page.locator("[data-qa='signup-button']")
        self.exisitng_email_error = page.get_by_text("Email Address already exist!")

    def signup_user(self, data: dict) -> SignupPageTwo:
        self.name_field.fill(data["name"])
        self.email_field.fill(data["email"])
        self.signup_button.click()
        return SignupPageTwo(self.page)

