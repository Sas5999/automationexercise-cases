from __future__ import annotations

from pages.base_page import BasePage
from pages.homepage import Homepage


class DeleteAccountPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.account_deleted_heading = page.get_by_text("Account Deleted!")
        self.continue_button = page.locator("[data-qa='continue-button']")

    def continue_after_deletion(self) -> Homepage:
        self.continue_button.click()
        return Homepage(self.page)

