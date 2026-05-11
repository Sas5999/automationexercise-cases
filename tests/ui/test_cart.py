from __future__ import annotations

import allure
import pytest
from playwright.sync_api import Page, expect

from pages.homepage import Homepage


@allure.feature("Cart")
@allure.story("Test Case 11")
@allure.title("Test Case 11: Verify Subscription in Cart page")
@pytest.mark.ui
@pytest.mark.cart
def test_cart_page_subscription(page: Page, checkout_data: dict):
    homepage = Homepage(page)
    homepage.verify_home_page_loaded()
    cart_page = homepage.open_cart_page()
    cart_page.verify_cart_visible()

    homepage.scroll_to_bottom()
    cart_page.cart_subscription_field.fill(checkout_data["subscription_email"])
    cart_page.cart_subcribe_button.click()
    expect(homepage.subscription_success_message).to_be_visible()
