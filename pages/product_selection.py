import random
from playwright.sync_api import Page
from log_setup.logger_setup import get_logger


class ProductPage:

    def __init__(self, page: Page):
        self.page = page
        self.logger = get_logger()

        self.home_link = page.get_by_role("link", name="Home")
        self.phones_category = page.get_by_role("link", name="Phones")
        self.products = page.locator(".card-block")
        self.add_to_cart = page.get_by_role("link", name="Add to cart")
        self.a = "card-block"

    def select_phone(self, ram: str, storage: str):

        self.logger.info("Navigating to Phones category")

        self.home_link.click()
        self.phones_category.click()

        self.products.first.wait_for()

        for product in self.products.all():

            desc = product.locator("p").inner_text()

            if ram in desc and storage in desc:

                title = product.locator("a").inner_text()
                self.logger.info(f"Selected phone: {title}")

                product.locator("a").click()
                break

        self.logger.info("Adding phone to cart")
        self.add_to_cart.click()

        dialog = self.page.wait_for_event("dialog")

        self.logger.info(f"Phone add-to-cart dialog: {dialog.message}")

        dialog.accept()
        assert dialog.message == "Product added."

        return title

    def select_random_laptop(self):

        self.logger.info("Navigating to Laptops category")

        self.home_link.click()
        self.page.wait_for_timeout(3000)
        self.page.get_by_role("link", name="Laptops").click()
        self.page.wait_for_timeout(3000)

        self.page.locator(".card-title").first.wait_for()

        # Get all laptops
        laptops = self.page.locator(".card-block").all()

        # Pick random laptop
        random_laptop = random.choice(laptops)
        title = random_laptop.locator("a").inner_text()

        self.logger.info(f"Selected random laptop: {title}")

        # Open laptop
        random_laptop.locator("a").click()

        # Add to cart
        with self.page.expect_event("dialog") as dialog_info:
            self.logger.info("Adding laptop to cart")
            self.add_to_cart.click()

        dialog = dialog_info.value
        self.logger.info(f"Laptop add-to-cart dialog: {dialog.message}")
        dialog.accept()

        assert dialog.message == "Product added."

        return title

    def select_random_monitor(self):

        self.logger.info("Navigating to Monitors category")

        self.home_link.click()
        self.page.wait_for_timeout(5000)
        self.page.get_by_role("link", name="Monitors").click()
        self.page.wait_for_timeout(5000)

        self.page.locator(".card-title").first.wait_for()

        # Get all monitors
        monitors = self.page.locator(".card-block").all()

        # Pick random monitor
        random_monitor = random.choice(monitors)
        title = random_monitor.locator("a").inner_text()

        self.logger.info(f"Selected random monitor: {title}")

        # Open monitor
        random_monitor.locator("a").click()

        # Add to cart
        with self.page.expect_event("dialog") as dialog_info:
            self.logger.info("Adding monitor to cart")
            self.add_to_cart.click()

        dialog = dialog_info.value
        self.logger.info(f"Monitor add-to-cart dialog: {dialog.message}")
        dialog.accept()

        assert dialog.message == "Product added."

        return title

    # def select_laptop_by_name(self, laptop_name: str):
    #
    #     self.logger.info("Navigating to Laptops category")
    #
    #     self.home_link.click()
    #     self.page.get_by_role("link", name="Laptops").click()
    #
    #     self.page.locator(".card-title").first.wait_for()
    #
    #     self.logger.info(f"Selecting laptop: {laptop_name}")
    #     self.page.get_by_role("link", name=laptop_name).click()
    #
    #     self.add_to_cart.wait_for()
    #
    #     self.logger.info("Adding laptop to cart")
    #     self.add_to_cart.click()
    #
    #     dialog = self.page.wait_for_event("dialog")
    #
    #     self.logger.info(f"Laptop add-to-cart dialog: {dialog.message}")
    #
    #     dialog.accept()
    #     assert dialog.message == "Product added."
    #
    #     return laptop_name
    #
    # def select_random_monitor(self):
    #
    #     self.logger.info("Navigating to Monitors category")
    #
    #     self.home_link.click()
    #     self.page.get_by_role("link", name="Monitors").click()
    #    # Wait for monitors to load
    #     self.page.locator(".card-title").first.wait_for()
    #
    #     # Get all products in the current category
    #     monitors = self.page.locator(".card-block").all()
    #
    #
    #
    #
    #     # Pick a random monitor
    #     random_monitor = random.choice(monitors)
    #     title = random_monitor.locator("a").inner_text()
    #
    #     self.logger.info(f"Selected random monitor: {title}")
    #
    #     # Click on product to open details
    #     random_monitor.locator("a").click()
    #
    #     # Click the "Add to cart" button inside the product page
    #     add_button = self.page.get_by_role("link", name="Add to cart")
    #     with self.page.expect_event("dialog") as dialog_info:
    #         self.logger.info("Adding monitor to cart")
    #         add_button.click()
    #
    #     dialog = dialog_info.value
    #     self.logger.info(f"Monitor add-to-cart dialog: {dialog.message}")
    #     dialog.accept()
    #     assert dialog.message == "Product added."
    #
    #     return title