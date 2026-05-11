from __future__ import annotations

from pages.base_page import BasePage
from pages.dashboard_page import DashboardPage


class AccountCreatedPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.account_created_heading = page.get_by_text("Account Created!")
        self.continue_button = page.locator("[data-qa='continue-button']")

    def continue_to_dashboard(self) -> DashboardPage:
        self.continue_button.click()
        return DashboardPage(self.page)

