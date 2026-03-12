import uuid
import pytest
from playwright.sync_api import Page

from log_setup.logger_setup import get_logger
from pages.checkout import CheckoutPage
from pages.cart import CartPage
from pages.product_selection import ProductPage
from pages.signup_login import AuthPage


logger = get_logger()

username = "user_" + str(uuid.uuid4())[:8]
password = "pass_" + str(uuid.uuid4())[:8]


@pytest.fixture(scope="session")
def login(page: Page):
    """
    Perform user signup and login once for the entire test session.

    This fixture:
    - Creates a unique user
    - Signs up the user
    - Logs in with the created credentials
    - Verifies that the login is successful
    - Returns the authenticated page instance
    """

    logger.info("Starting signup and login process")

    auth = AuthPage(page)

    auth.signup(username, password)
    auth.click_button("Sign up")

    dialog = page.wait_for_event("dialog")
    logger.info(f"Signup dialog message: {dialog.message}")
    dialog.accept()

    auth.login(username, password)
    auth.click_button("Log in")

    page.wait_for_selector("#nameofuser")

    welcome_text = page.locator("#nameofuser").inner_text()

    logger.info(f"Login successful. Message: {welcome_text}")

    assert f"Welcome {username}" in welcome_text
    assert page.locator("#logout2").is_visible()

    return page


@pytest.fixture(scope="session")
def added_products():
    """
    Store the list of products added to the cart
    so that they can be verified later in the cart test.
    """
    return []


def test_products(login, added_products):
    """
    Verify that a phone with specific RAM and storage
    can be selected from the Phones category and added to the cart.
    """

    logger.info("Selecting phone product")

    product_page = ProductPage(login)

    product_name = product_page.select_phone("1GB", "16GB")

    logger.info(f"Phone added to cart: {product_name}")

    added_products.append(product_name)


def test_laptop(login, added_products):
    """
    Verify that a laptop can be selected by its name
    and successfully added to the cart.
    """

    logger.info("Selecting laptop product")

    product_page = ProductPage(login)

    product_name = product_page.select_laptop_by_name("MacBook air")

    logger.info(f"Laptop added to cart: {product_name}")

    added_products.append(product_name)


def test_monitor(login, added_products):
    """
    Verify that a random monitor can be selected
    from the Monitors category and added to the cart.
    """

    logger.info("Selecting random monitor")

    product_page = ProductPage(login)

    product_name = product_page.select_random_monitor()

    logger.info(f"Monitor added to cart: {product_name}")

    added_products.append(product_name)


def test_verify_cart(login, added_products):
    """
    Verify that the number of products in the cart
    matches the number of products added during the tests.
    """

    expected_products = len(added_products)

    logger.info(f"Verifying cart. Expected products: {expected_products}")

    cart_page = CartPage(login)

    cart_page.verify_cart(expected_products)


def test_place_order_and_verify(login):
    """
    Verify the complete checkout process.

    Steps:
    - Capture the total cart amount
    - Fill the purchase form with dummy test data
    - Place the order
    - Verify the confirmation message
    - Verify confirmation details including:
        * Total amount
        * User name
        * Last four digits of the card
    """

    logger.info("Starting checkout process")

    checkout = CheckoutPage(login)

    cart_total = checkout.get_cart_total()
    logger.info(f"Cart total captured: {cart_total}")

    data = checkout.generate_dummy_data()
    logger.info(f"Checkout test data: {data}")

    checkout.place_order()
    checkout.fill_purchase_form(data)
    checkout.click_purchase()

    logger.info("Verifying confirmation message")

    assert checkout.get_confirmation_message() == "Thank you for your purchase!"

    details = checkout.get_confirmation_details()
    logger.info(f"Confirmation details: {details}")
    assert f"{cart_total} USD" in details
    assert data["name"] in details
    assert data["card"][-4:] in details

    checkout.close_confirmation()

    logger.info("Checkout test completed successfully")