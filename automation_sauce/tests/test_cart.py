

from playwright.sync_api import Page, expect

from automation_sauce.src.pages.CartPage import CartPage
from automation_sauce.src.pages.LoginPage import LoginPage


def test_empty_cart_navigation(set_up_tear_down)->None:
    page = set_up_tear_down
    login_p = LoginPage(page)
    product_p = login_p.do_login(credentials={"username": "standard_user", "password": "secret_sauce"})
    product_p.click_add_to_cart_icon()
    assert "id=" not in page.url
#
# def test_cart_with_multiple_items(set_up_tear_down)->None:
#     page = set_up_tear_down
#     login_p = LoginPage(page)
#     product_p = login_p.do_login(credentials={"username": "standard_user", "password": "secret_sauce"})
#     expect(page.locator(".title")).to_have_text("Products")
#     assert page.url == "https://www.saucedemo.com/inventory.html"
#     product_cards = page.locator('.inventory_item')
#     items_to_add = 5
#     for i in range(items_to_add):
#         card = product_cards.nth(i)
#         add_btn = card.locator('button[data-test^="add-to-cart-"]')
#
#         add_btn.scroll_into_view_if_needed()
#         expect(add_btn).to_be_visible()
#         add_btn.click()


def test_cart_with_multiple_items(set_up_tear_down) -> None:
    page = set_up_tear_down


    login_p = LoginPage(page)
    product_p = login_p.do_login(
        credentials={"username": "standard_user", "password": "secret_sauce"}
    )
    assert page.url == "https://www.saucedemo.com/inventory.html"
    product_cards = page.locator(".inventory_item")
    items_to_add = 5
    expect(product_cards.first).to_be_visible()

    for i in range(items_to_add):
        card = product_cards.nth(i)
        add_btn = card.locator('button[data-test^="add-to-cart-"]')

        expect(add_btn).to_be_visible()
        add_btn.click()

    page.locator(".shopping_cart_link").click()
    expect(page).to_have_url("https://www.saucedemo.com/cart.html")

    cart_items = page.locator(".cart_item")
    expect(cart_items.first).to_be_visible()

    for i in range(items_to_add):
        item = cart_items.nth(i)
        item_name = item.locator(".inventory_item_name")

        item_name.click()
        current_url = page.url
        assert "id=" in current_url, f"Product page URL missing ID: {current_url}"

        product_id = current_url.split("id=")[1]

        print(f"Verified product with ID: {product_id}")
        page.go_back()
        expect(page).to_have_url("https://www.saucedemo.com/cart.html")


def test_add_verify_remove_items(set_up_tear_down) -> None:
    page = set_up_tear_down
    login_p = LoginPage(page)
    product_p = login_p.do_login(
        credentials={"username": "standard_user", "password": "secret_sauce"}
    )

    expect(page.locator(".title")).to_have_text("Products")
    assert page.url == "https://www.saucedemo.com/inventory.html"
    product_cards = page.locator(".inventory_item")
    items_to_add = 5

    expect(product_cards.first).to_be_visible()

    added_item_names = []

    for i in range(items_to_add):
        card = product_cards.nth(i)
        item_name = card.locator(".inventory_item_name").inner_text()
        added_item_names.append(item_name)

        add_btn = card.locator('button[data-test^="add-to-cart-"]')
        expect(add_btn).to_be_visible()
        add_btn.click()
    page.locator(".shopping_cart_link").click()
    expect(page).to_have_url("https://www.saucedemo.com/cart.html")
    cart_items = page.locator(".cart_item")
    cart_item_names = cart_items.locator(".inventory_item_name").all_text_contents()
    assert cart_item_names == added_item_names[:items_to_add]
    for i in range(items_to_add):
        cart_items = page.locator(".cart_item")  # refresh locator
        cart_count_before = cart_items.count()

        item = cart_items.nth(0)
        item_name = item.locator(".inventory_item_name").inner_text()

        remove_btn = item.locator('button[data-test^="remove-"]')
        expect(remove_btn).to_be_visible()

        remove_btn.click()

        cart_items_after = page.locator(".cart_item")
        expect(cart_items_after).to_have_count(cart_count_before - 1)


        remaining_names = cart_items_after.locator(".inventory_item_name").all_text_contents()
        assert item_name not in remaining_names, f"{item_name} was not removed from cart."

    expect(page.locator(".cart_item")).to_have_count(0)

def test_add_items_and_checkout(set_up_tear_down) -> None:
    page = set_up_tear_down
    login_p = LoginPage(page)
    cart_p = CartPage(page)
    product_p = login_p.do_login(
        credentials={"username": "standard_user", "password": "secret_sauce"}
    )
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
    assert page.url == "https://www.saucedemo.com/cart.html"
    cart_p.click_checkout_btn()
    assert page.url == "https://www.saucedemo.com/checkout-step-one.html"

def test_empty_checkout(set_up_tear_down) -> None:
    page = set_up_tear_down
    login_p = LoginPage(page)
    cart_p = CartPage(page)
    product_p = login_p.do_login(
        credentials={"username": "standard_user", "password": "secret_sauce"}
    )
    assert page.url == "https://www.saucedemo.com/inventory.html"
    product_p.click_add_to_cart_icon()
    assert page.url == "https://www.saucedemo.com/cart.html"
    cart_p.click_checkout_btn()
    assert page.url == "https://www.saucedemo.com/checkout-step-one.html"











