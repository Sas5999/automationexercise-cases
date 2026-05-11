from __future__ import annotations

from pages.account_created import AccountCreatedPage
from pages.base_page import BasePage


class SignupPageTwo(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.singup_form_heading = page.get_by_text("Enter Account Information")
        self.gender_radio = page.locator("#id_gender1")
        self.name_field = page.locator("#name")
        self.password_field = page.locator("#password")
        self.day_dropdown = page.locator("#days")
        self.month_dropdown = page.locator("#months")
        self.year_dropdown = page.locator("#years")
        self.newsletter_checkbox = page.locator("#newsletter")
        self.updates_checkbox = page.locator("#optin")
        self.first_name = page.locator("#first_name")
        self.last_name = page.locator("#last_name")
        self.company = page.locator("#company")
        self.address1 = page.locator("#address1")
        self.address2 = page.locator("#address2")
        self.country = page.locator("#country")
        self.state = page.locator("#state")
        self.city = page.locator("#city")
        self.zipcode = page.locator("#zipcode")
        self.mobile_number = page.locator("#mobile_number")
        self.create_account_button = page.locator("[data-qa='create-account']")

    def fill_signup_form(self, data: dict) -> None:
        self.gender_radio.check()
        self.name_field.fill(data["name"])
        self.password_field.fill(data["password"])
        self.day_dropdown.select_option(data["day"])
        self.month_dropdown.select_option(data["month"])
        self.year_dropdown.select_option(data["year"])

        if data.get("newsletter"):
            self.newsletter_checkbox.check()
        if data.get("updates"):
            self.updates_checkbox.check()

        self.first_name.fill(data["first_name"])
        self.last_name.fill(data["last_name"])
        self.company.fill(data["company"])
        self.address1.fill(data["address1"])
        self.address2.fill(data["address2"])
        self.country.select_option(data["country"])
        self.state.fill(data["state"])
        self.city.fill(data["city"])
        self.zipcode.fill(data["zipcode"])
        self.mobile_number.fill(data["mobile"])

    def submit(self) -> AccountCreatedPage:
        self.create_account_button.click()
        return AccountCreatedPage(self.page)

