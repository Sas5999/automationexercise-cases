from __future__ import annotations

from pages.base_page import BasePage


class ContactusPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.contactus_heading = page.get_by_text("Get In Touch")
        self.contactus_name = page.locator("[data-qa='name']")
        self.contactus_email = page.locator("[data-qa='email']")
        self.contactus_subject = page.locator("[data-qa='subject']")
        self.contactus_message = page.locator("[data-qa='message']")
        self.upload_contact_us_file = page.locator("input[name='upload_file']")
        self.contactus_submit = page.locator("[data-qa='submit-button']")
        self.contactus_success_message = page.get_by_text("Success! Your details have been submitted successfully.").first
        self.home_button = page.locator(".btn.btn-success")

    def submit_form(self, data: dict) -> None:
        self.contactus_name.fill(data["name"])
        self.contactus_email.fill(data["email"])
        self.contactus_subject.fill(data["subject"])
        self.contactus_message.fill(data["message"])

    def submit_filled_form(self) -> None:
        self.contactus_submit.click()

    def go_back_to_home_from_contact_us(self) -> None:
        self.home_button.click()
