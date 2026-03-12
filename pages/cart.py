from playwright.sync_api import Page
from log_setup.logger_setup import get_logger


class CartPage:

    def __init__(self, page: Page):
        self.page = page
        self.logger = get_logger()

        self.cart_link = page.locator("#cartur")
        self.cart_items = page.locator("#tbodyid tr")
        self.delete_buttons = page.locator("text=Delete")

    def verify_cart(self, expected_products):

        self.logger.info("Opening cart page")

        self.page.wait_for_selector("#cartur")
        self.cart_link.click()

        self.page.wait_for_selector("#tbodyid")

        actual_products = self.cart_items.count()

        self.logger.info(f"Expected products: {expected_products}")
        self.logger.info(f"Actual products: {actual_products}")

        assert actual_products == expected_products

        self.logger.info("Cart verification successful")