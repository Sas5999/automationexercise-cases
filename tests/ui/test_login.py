from __future__ import annotations

import allure
import pytest
from playwright.sync_api import Page, expect

from pages.homepage import Homepage
from pages.login_page import LoginPage
from tests.ui.workflows import delete_logged_in_account, register_user


@allure.feature("Authentication")
@allure.story("Test Case 2")
@allure.title("Test Case 2: Login User with correct email and password")
@pytest.mark.ui
@pytest.mark.auth
@pytest.mark.smoke
def test_valid_login(page: Page, test_user: dict):
    dashboard_page = register_user(page, test_user)
    dashboard_page.logout_user()

    homepage = Homepage(page)
    homepage.open_login_page()
    login_page = LoginPage(page)
    dashboard_page = login_page.login_user(test_user["email"], test_user["password"])
    dashboard_page.verify_logged_in()
    delete_logged_in_account(page)


@allure.feature("Authentication")
@allure.story("Test Case 3")
@allure.title("Test Case 3: Login User with incorrect email and password")
@pytest.mark.ui
@pytest.mark.auth
def test_invalid_login(page: Page):
    homepage = Homepage(page)
    homepage.verify_home_page_loaded()
    homepage.open_login_page()

    login_page = LoginPage(page)
    login_page.login_user("invalid.user@yopmail.com", "WrongPassword!")
    expect(login_page.login_error).to_be_visible()


@allure.feature("Authentication")
@allure.story("Test Case 4")
@allure.title("Test Case 4: Logout User")
@pytest.mark.ui
@pytest.mark.auth
def test_logout_user(page: Page, test_user: dict):
    dashboard_page = register_user(page, test_user)
    login_page = dashboard_page.logout_user()
    expect(login_page.login_page_heading).to_be_visible()

    homepage = Homepage(page)
    homepage.open_login_page()
    login_page = LoginPage(page)
    login_page.login_user(test_user["email"], test_user["password"])
    delete_logged_in_account(page)
