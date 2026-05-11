from __future__ import annotations

from typing import TYPE_CHECKING

from playwright.sync_api import expect

from pages.base_page import BasePage

if TYPE_CHECKING:
    from pages.delete_account_page import DeleteAccountPage
    from pages.login_page import LoginPage


class DashboardPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.logged_in_as_text = page.get_by_text("Logged in as")
        self.delete_account_button = page.get_by_text("Delete Account")
        self.logout_button = page.get_by_text("Logout")

    def verify_logged_in(self, username: str | None = None) -> None:
        expect(self.logged_in_as_text).to_be_visible()
        if username:
            expect(self.logged_in_as_text).to_contain_text(username)

    def delete_account(self) -> DeleteAccountPage:
        from pages.delete_account_page import DeleteAccountPage

        self.delete_account_button.click()
        return DeleteAccountPage(self.page)

    def logout_user(self) -> LoginPage:
        from pages.login_page import LoginPage

        self.logout_button.click()
        return LoginPage(self.page)
