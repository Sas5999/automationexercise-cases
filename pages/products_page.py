from __future__ import annotations

import re

from playwright.sync_api import Locator, expect

from pages.base_page import BasePage
from pages.product_details_page import ProductDetialsPage


class ProductsPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.all_products_heading = page.get_by_text("All Products")
        self.prodcut_page_heading = self.all_products_heading
        self.search_field = page.locator("#search_product")
        self.search_button = page.locator("#submit_search")
        self.searched_product = page.get_by_text("Searched Products")
        self.continute_shopping_button = page.get_by_role("button", name="Continue Shopping")
        self.view_cart_button = page.get_by_role("link", name="View Cart")
        self.category_sidebar = page.get_by_text("Category")
        self.brand_sidebar = page.get_by_text("Brands")
        self.first_prodcuct = page.locator("a[href='/product_details/1']").first
        self.second_prodcuct = page.locator("a[href='/product_details/2']").first
        self.first_product_name = page.get_by_text("Blue Top")
        self.first_product_price = page.get_by_text("Rs. 500").first
        self.second_product_price = page.get_by_text("Rs. 400").first
        self.first_product_image = page.locator("img[src='/get_product_picture/1']").first
        self.second_product_image = page.locator("img[src='/get_product_picture/2']").first

    def verify_products_page_loaded(self) -> None:
        expect(self.all_products_heading).to_be_visible()

    def open_first_product_details(self) -> ProductDetialsPage:
        self.first_prodcuct.click()
        return ProductDetialsPage(self.page)

    def search_product_by_name(self, product_name: str) -> None:
        self.search_field.fill(product_name)
        self.search_button.click()

    def add_product_to_cart_by_id(self, product_id: int) -> None:
        self.page.locator(f"a[data-product-id='{product_id}']").first.click(force=True)

    def add_first_two_products_to_cart(self) -> None:
        self.add_product_to_cart_by_id(1)
        self.continute_shopping_button.click()
        self.add_product_to_cart_by_id(2)

    def click_view_cart(self) -> None:
        self.view_cart_button.click()

    def category_group(self, group_name: str) -> Locator:
        return self.page.locator(f"a[href='#{group_name}']")

    def category_link(self, subcategory_name: str) -> Locator:
        return self.page.locator(".panel-body a").filter(has_text=re.compile(subcategory_name, re.I)).first

    def brand_link(self, brand_name: str) -> Locator:
        return self.page.locator(".brands_products a").filter(has_text=re.compile(brand_name, re.I)).first

    def open_category(self, group_name: str, subcategory_name: str) -> None:
        self.category_group(group_name).click()
        self.category_link(subcategory_name).click()

    def open_brand(self, brand_name: str) -> None:
        self.brand_link(brand_name).click()

