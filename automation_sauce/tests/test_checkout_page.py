import pytest
from playwright.sync_api import Page, expect

from automation_sauce.src.pages.CartPage import CartPage
from automation_sauce.src.pages.CheckoutPage import CheckoutPage
from automation_sauce.src.pages.LoginPage import LoginPage


def test_valid_checkout_credentials(set_up_tear_down) -> None:
    page: Page = set_up_tear_down
    login_p = LoginPage(page)
    cart_p = CartPage(page)
    checkout_p = CheckoutPage(page)

    credentials = {
        "username": "standard_user",
        "password": "secret_sauce"
    }

    product_p = login_p.do_login(credentials)
    assert page.url == "https://www.saucedemo.com/inventory.html"

    product_cards = page.locator(".inventory_item")
    items_to_add = 5
    expect(product_cards.first).to_be_visible()

    for i in range(items_to_add):
        card = product_cards.nth(i)
        add_btn = card.locator('button[data-test^="add-to-cart-"]')
        expect(add_btn).to_be_visible()
        add_btn.click()

    product_p.click_add_to_cart_icon()
    cart_p.click_checkout_btn()
    assert page.url == "https://www.saucedemo.com/checkout-step-one.html"

    checkout_credentials = {
        "firstname": "Test",
        "lastname": "User",
        "zipcode": "143901"
    }
    checkout_p.enter_valid_credentials(checkout_credentials)
    checkout_p.click_continue_btn()
    assert page.url == "https://www.saucedemo.com/checkout-step-two.html"

def test_cancel_checkout(set_up_tear_down) -> None:
    page: Page = set_up_tear_down
    login_p = LoginPage(page)
    cart_p = CartPage(page)
    checkout_p = CheckoutPage(page)

    credentials = {
        "username": "standard_user",
        "password": "secret_sauce"
    }

    product_p = login_p.do_login(credentials)
    assert page.url == "https://www.saucedemo.com/inventory.html"

    product_cards = page.locator(".inventory_item")
    items_to_add = 5
    expect(product_cards.first).to_be_visible()

    for i in range(items_to_add):
        card = product_cards.nth(i)
        add_btn = card.locator('button[data-test^="add-to-cart-"]')
        expect(add_btn).to_be_visible()
        add_btn.click()

    product_p.click_add_to_cart_icon()
    cart_p.click_checkout_btn()
    assert page.url == "https://www.saucedemo.com/checkout-step-one.html"

    checkout_credentials = {
        "firstname": "Test",
        "lastname": "User",
        "zipcode": "143901"
    }
    checkout_p.enter_valid_credentials(checkout_credentials)
    checkout_p.click_cancel_btn()
    assert page.url == "https://www.saucedemo.com/cart.html"


def test_empty_checkout(set_up_tear_down) -> None:

    page: Page = set_up_tear_down
    login_p = LoginPage(page)
    cart_p = CartPage(page)
    checkout_p = CheckoutPage(page)

    credentials = {
        "username": "standard_user",
        "password": "secret_sauce"
    }

    product_p = login_p.do_login(credentials)
    assert page.url == "https://www.saucedemo.com/inventory.html"

    product_cards = page.locator(".inventory_item")
    items_to_add = 5
    expect(product_cards.first).to_be_visible()

    for i in range(items_to_add):
        card = product_cards.nth(i)
        add_btn = card.locator('button[data-test^="add-to-cart-"]')
        expect(add_btn).to_be_visible()
        add_btn.click()

    product_p.click_add_to_cart_icon()
    cart_p.click_checkout_btn()
    assert page.url == "https://www.saucedemo.com/checkout-step-one.html"

    checkout_credentials = {
        "firstname": "",
        "lastname": "",
        "zipcode": ""
    }
    checkout_p.enter_valid_credentials(checkout_credentials)
    checkout_p.click_continue_btn()
    assert page.url == "https://www.saucedemo.com/checkout-step-one.html"


@pytest.mark.parametrize(
    "credentials_checkout",
    [
        {"firstname": "stand_sauce", "lastname": "secre_sauce", "zipcode": "143901"},
        {"firstname": "stand%^%$^", "lastname": "1234", "zipcode": "abcdrt"},
        {"firstname": "$%^^%%", "lastname": "%$^^$#$", "zipcode": "$%$$^"},
        {"firstname": "12234", "lastname": "2323445", "zipcode": "0989900098878"},
        {"firstname": "frfireo", "lastname": "hfbjbf", "zipcode": "1"},
        {"firstname": "##$dffg12", "lastname": "secre", "zipcode": "143gbn"},
    ]
)
def test_checkout_with_invalid_credentials(
    set_up_tear_down,
    credentials_checkout
) -> None:

    page: Page = set_up_tear_down

    login_p = LoginPage(page)
    cart_p = CartPage(page)
    checkout_p = CheckoutPage(page)


    product_p = login_p.do_login({
        "username": "standard_user",
        "password": "secret_sauce"
    })
    assert page.url == "https://www.saucedemo.com/inventory.html"


    product_cards = page.locator(".inventory_item")
    items_to_add = 5
    expect(product_cards.first).to_be_visible()

    for i in range(items_to_add):
        product_cards.nth(i).locator(
            'button[data-test^="add-to-cart-"]'
        ).click()


    product_p.click_add_to_cart_icon()
    cart_p.click_checkout_btn()
    assert page.url == "https://www.saucedemo.com/checkout-step-one.html"

    checkout_p.enter_valid_credentials(credentials_checkout)
    checkout_p.click_continue_btn()
    expect(checkout_p._empty_error_message).to_be_visible()


def test_item_subtotal_and_finish(set_up_tear_down) -> None:
    page: Page = set_up_tear_down
    login_p = LoginPage(page)
    cart_p = CartPage(page)
    checkout_p = CheckoutPage(page)
    product_p = login_p.do_login({
        "username": "standard_user",
        "password": "secret_sauce"
    })
    assert page.url == "https://www.saucedemo.com/inventory.html"
    product_cards = page.locator(".inventory_item")
    items_to_add = 2
    expect(product_cards.first).to_be_visible()
    for i in range(items_to_add):
        product_cards.nth(i).locator(
            'button[data-test^="add-to-cart-"]'
        ).click()

    product_p.click_add_to_cart_icon()
    cart_p.click_checkout_btn()
    assert page.url == "https://www.saucedemo.com/checkout-step-one.html"

    checkout_credentials = {
        "firstname": "Test",
        "lastname": "User",
        "zipcode": "143901"
    }
    checkout_p.enter_valid_credentials(checkout_credentials)
    checkout_p.click_continue_btn()
    assert page.url == "https://www.saucedemo.com/checkout-step-two.html"

    item_prices = page.locator('[data-test="inventory-item-price"]').all_inner_texts()
    items_total = sum(float(price[1:]) for price in item_prices)

    subtotal_text = page.locator('[data-test="subtotal-label"]').inner_text()
    subtotal = float(subtotal_text.split('$')[1])

    assert round(subtotal, 2) == round(items_total, 2)
    checkout_p.click_finish_btn()
    assert page.url == "https://www.saucedemo.com/checkout-complete.html"



















