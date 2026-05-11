from __future__ import annotations

import allure
import pytest
from playwright.sync_api import Page, expect

from pages.homepage import Homepage
from pages.signup_page import SignupPage
from tests.ui.workflows import delete_logged_in_account, login_user, register_user


@allure.feature("Authentication")
@allure.story("Test Case 1")
@allure.title("Test Case 1: Register User")
@pytest.mark.ui
@pytest.mark.auth
@pytest.mark.smoke
def test_register_user(page: Page, test_user: dict):
    register_user(page, test_user)
    delete_logged_in_account(page)


@allure.feature("Authentication")
@allure.story("Test Case 5")
@allure.title("Test Case 5: Register User with existing email")
@pytest.mark.ui
@pytest.mark.auth
def test_existing_user_register(page: Page, test_user: dict):
    dashboard_page = register_user(page, test_user)
    dashboard_page.logout_user()

    signup_page = SignupPage(page)
    signup_page.signup_user({"name": test_user["name"], "email": test_user["email"]})
    expect(signup_page.exisitng_email_error).to_be_visible()

    login_user(page, test_user)
    delete_logged_in_account(page)
