import random
from playwright.sync_api import Page
from log_setup.logger_setup import get_logger


class CheckoutPage:

    def __init__(self, page: Page):
        self.page = page
        self.logger = get_logger()

        self.place_order_btn = page.locator("//button[text()='Place Order']")
        self.purchase_btn = page.locator("//button[text()='Purchase']")

        self.name = page.locator("#name")
        self.country = page.locator("#country")
        self.city = page.locator("#city")
        self.card = page.locator("#card")
        self.month = page.locator("#month")
        self.year = page.locator("#year")

        self.total_price = page.locator("#totalp")

        self.confirmation_title = page.locator(".sweet-alert h2")
        self.confirmation_text = page.locator(".sweet-alert p")

        self.ok_btn = page.locator("//button[text()='OK']")

    def generate_dummy_data(self):

        data = {
            "name": "parna",
            "country": "India",
            "city": "Kolkata",
            "card": "4999999999999999",
            "month": "12",
            "year": str(random.randint(2026, 2032))
        }

        self.logger.info(f"Generated checkout test data: {data}")

        return data

    def place_order(self):
        self.logger.info("Clicking Place Order button")
        self.place_order_btn.click()

    def fill_purchase_form(self, data):

        self.logger.info("Filling purchase form")

        self.name.fill(data["name"])
        self.country.fill(data["country"])
        self.city.fill(data["city"])
        self.card.fill(data["card"])
        self.month.fill(data["month"])
        self.year.fill(data["year"])

        self.logger.info("Purchase form filled successfully")

    def click_purchase(self):
        self.logger.info("Clicking Purchase button")
        self.purchase_btn.click()

    def get_cart_total(self):
        total = self.total_price.text_content().strip()
        self.logger.info(f"Captured cart total: {total}")
        return total

    def get_confirmation_message(self):
        message = self.confirmation_title.text_content().strip()
        self.logger.info(f"Confirmation message: {message}")
        return message

    def get_confirmation_details(self):
        details = self.confirmation_text.text_content().strip()
        self.logger.info(f"Confirmation details: {details}")
        return details

    def close_confirmation(self):
        self.logger.info("Closing confirmation modal")
        self.ok_btn.click()