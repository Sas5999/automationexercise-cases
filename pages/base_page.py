from __future__ import annotations

from playwright.sync_api import Locator, Page, expect


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def wait_for_page(self) -> None:
        self.page.wait_for_load_state("domcontentloaded")

    def scroll_to_bottom(self) -> None:
        self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")

    def scroll_to_top(self) -> None:
        self.page.evaluate("window.scrollTo(0, 0)")

    def expect_visible(self, locator: Locator) -> None:
        expect(locator).to_be_visible()
