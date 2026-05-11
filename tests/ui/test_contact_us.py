from __future__ import annotations

import allure
import pytest
from playwright.sync_api import Page, expect

from pages.contact_us import ContactusPage
from pages.homepage import Homepage
from tests.ui.workflows import sample_upload_path


@allure.feature("Support")
@allure.story("Test Case 6")
@allure.title("Test Case 6: Contact Us Form")
@pytest.mark.ui
def test_contact_form(page: Page):
    homepage = Homepage(page)
    homepage.verify_home_page_loaded()
    homepage.open_contact_us()

    contactus_page = ContactusPage(page)
    expect(contactus_page.contactus_heading).to_be_visible()
    contactus_page.submit_form(
        {
            "name": "Test User",
            "email": "test.user@yopmail.com",
            "subject": "Feedback for Automation Exercise",
            "message": "This message validates the Contact Us flow.",
        }
    )
    contactus_page.upload_contact_us_file.set_input_files(sample_upload_path())

    page.on("dialog", lambda dialog: dialog.accept())
    contactus_page.submit_filled_form()
    page.wait_for_timeout(4_000)
    assert page.get_by_text("Success! Your details have been submitted successfully.").count() > 0
    contactus_page.go_back_to_home_from_contact_us()
    expect(homepage.hero_text).to_be_visible()
