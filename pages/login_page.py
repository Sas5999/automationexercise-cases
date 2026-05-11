from __future__ import annotations

from typing import TYPE_CHECKING

from pages.base_page import BasePage

if TYPE_CHECKING:
    from pages.dashboard_page import DashboardPage
    from pages.signup_page import SignupPage


class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.login_page_heading = page.get_by_text("Login to your account")
        self.signup_heading = page.get_by_text("New User Signup!")
        self.login_email_field = page.locator("[data-qa='login-email']")
        self.login_password_field = page.locator("[data-qa='login-password']")
        self.login_button = page.locator("[data-qa='login-button']")
        self.login_error = page.get_by_text("Your email or password is incorrect!")
        self.signup_name_field = page.locator("[data-qa='signup-name']")
        self.signup_email_field = page.locator("[data-qa='signup-email']")
        self.signup_button = page.locator("[data-qa='signup-button']")

    def login_user(self, email: str, password: str) -> DashboardPage:
        from pages.dashboard_page import DashboardPage

        self.login_email_field.fill(email)
        self.login_password_field.fill(password)
        self.login_button.click()
        return DashboardPage(self.page)

    def signup_user(self, data: dict) -> SignupPage:
        from pages.signup_page import SignupPage

        self.signup_name_field.fill(data["name"])
        self.signup_email_field.fill(data["email"])
        self.signup_button.click()
        return SignupPage(self.page)
