from __future__ import annotations

import re

import allure
import pytest
from playwright.sync_api import Page, expect

from pages.homepage import Homepage


@allure.feature("Navigation")
@allure.story("Test Case 7")
@allure.title("Test Case 7: Verify Test Cases Page")
@pytest.mark.ui
def test_testcases_button_functionality(page: Page):
    homepage = Homepage(page)
    homepage.verify_home_page_loaded()
    homepage.open_test_cases()
    expect(page).to_have_url(re.compile(r".*/test_cases$"))


@allure.feature("Subscription")
@allure.story("Test Case 10")
@allure.title("Test Case 10: Verify Subscription in home page")
@pytest.mark.ui
def test_subscribe_newsletter(page: Page, checkout_data: dict):
    homepage = Homepage(page)
    homepage.verify_home_page_loaded()
    homepage.subscribe_to_newsletter(checkout_data["subscription_email"])
    expect(homepage.subscription_success_message).to_be_visible()
