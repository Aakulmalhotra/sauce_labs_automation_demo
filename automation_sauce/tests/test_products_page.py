from itertools import product

from playwright.sync_api import Page, expect
import pytest

from automation_sauce.src.pages.LoginPage import LoginPage


def test_logout(set_up_tear_down)->None:
    page = set_up_tear_down
    login_p = LoginPage(page)
    product_p = login_p.do_login(credentials={"username":"standard_user", "password":"secret_sauce"})
    product_p.click_line_navigation()
    product_p.click_logout_btn()
    assert page.url == "https://www.saucedemo.com/"

def test_add_single_item_to_the_cart(set_up_tear_down)->None:
    page = set_up_tear_down
    login_p = LoginPage(page)
    product_p = login_p.do_login(credentials={"username": "standard_user", "password": "secret_sauce"})
    product_p.click_single_item()
    product_p.click_add_to_cart_icon()
    page.locator("//div[@class='cart_item_label']/child::a[@data-test='item-4-title-link']").click()

    assert "id=4" in page.url


def test_add_multiple_items_to_the_cart(set_up_tear_down)->None:
    page = set_up_tear_down
    login_p = LoginPage(page)
    product_p = login_p.do_login(credentials={"username": "standard_user", "password": "secret_sauce"})
    product_p.click_multiple_items()

def test_navigate_to_all_items(set_up_tear_down)->None:
    page = set_up_tear_down
    login_p = LoginPage(page)
    product_p = login_p.do_login(credentials={"username": "standard_user", "password": "secret_sauce"})
    product_p.click_line_navigation()
    product_p.click_all_items_btn()
    assert page.url=="https://www.saucedemo.com/inventory.html"

def test_navigate_to_about(set_up_tear_down)->None:
    page = set_up_tear_down
    login_p = LoginPage(page)
    product_p = login_p.do_login(credentials={"username": "standard_user", "password": "secret_sauce"})
    product_p.click_line_navigation()
    product_p.click_about_btn()
    # assert page.url=="https://saucelabs.com/"

def test_logout_btn(set_up_tear_down)->None:
    page = set_up_tear_down
    login_p = LoginPage(page)
    product_p = login_p.do_login(credentials={"username": "standard_user", "password": "secret_sauce"})
    product_p.click_line_navigation()
    product_p.click_logout_btn()
    assert page.url=="https://www.saucedemo.com/"

def test_reset_app_state_btn(set_up_tear_down)->None:
    page = set_up_tear_down
    login_p = LoginPage(page)
    product_p = login_p.do_login(credentials={"username": "standard_user", "password": "secret_sauce"})
    product_p.click_line_navigation()
    product_p.click_reset_app_state()

def test_filter_items_a_z(set_up_tear_down)->None:
    page = set_up_tear_down
    login_p = LoginPage(page)
    product_p = login_p.do_login(credentials={"username": "standard_user", "password": "secret_sauce"})
    product_p.click_filter_icon()
    product_p.click_filter_a_to_z()
    expect(product_p._active_filter_option).to_have_text("Name (A to Z)")

def test_filter_items_z_a(set_up_tear_down)->None:
    page = set_up_tear_down
    login_p = LoginPage(page)
    product_p = login_p.do_login(credentials={"username": "standard_user", "password": "secret_sauce"})
    product_p.click_filter_icon()
    product_p.click_filter_z_to_a()
    expect(product_p._active_filter_option).to_have_text("Name (Z to A)")

def test_filter_low_high(set_up_tear_down)->None:
    page = set_up_tear_down
    login_p = LoginPage(page)
    product_p = login_p.do_login(credentials={"username": "standard_user", "password": "secret_sauce"})
    product_p.click_filter_icon()
    product_p.click_filter_low_to_high()
    expect(product_p._active_filter_option).to_have_text("Price (low to high)")
#
#
#
#
# def test_filter_high_low(set_up_tear_down)->None:
#     page = set_up_tear_down
#     login_p = LoginPage(page)
#     product_p = login_p.do_login(credentials={"username": "standard_user", "password": "secret_sauce"})
#
#     product_p.click_filter_icon()
#     product_p.click_filter_high_to_low()
#
#     expect(product_p._active_filter_option).to_have_text("Price (high to low)")
#
# # def test_twitter_link(set_up_tear_down)->None:
# #     page = set_up_tear_down
# #     login_p = LoginPage(page)
# #     product_p = login_p.do_login(credentials={"username": "standard_user", "password": "secret_sauce"})
# #     page.locator("//a[normalize-space()='Twitter']").click()
# #     assert "https://x.com/saucelabs" in page.url
# #
# # def test_linkedin_link(set_up_tear_down)->None:
# #     page = set_up_tear_down
# #     login_p = LoginPage(page)
# #     product_p = login_p.do_login(credentials={"username": "standard_user", "password": "secret_sauce"})
# #     page.locator("//a[normalize-space()='LinkedIn']").click()
# #     assert "https://www.linkedin.com/company/sauce-labs/" in page.url
# #
# # def test_facebook_link(set_up_tear_down)->None:
# #     page = set_up_tear_down
# #     login_p = LoginPage(page)
# #     product_p = login_p.do_login(credentials={"username": "standard_user", "password": "secret_sauce"})
# #     page.locator("//a[normalize-space()='Facebook']").click()
# #     assert "https://www.facebook.com/saucelabs" in page.url
#
#
#
def test_check_count_items_added_to_cart(set_up_tear_down) -> None:
    page = set_up_tear_down
    login_p = LoginPage(page)
    login_p.do_login(
        credentials={"username": "standard_user", "password": "secret_sauce"}
    )
    expect(page.locator(".title")).to_have_text("Products")
    assert page.url == "https://www.saucedemo.com/inventory.html"
    product_cards = page.locator('.inventory_item')
    items_to_add = 5
    for i in range(items_to_add):
        card = product_cards.nth(i)
        add_btn = card.locator('button[data-test^="add-to-cart-"]')

        add_btn.scroll_into_view_if_needed()
        expect(add_btn).to_be_visible()
        add_btn.click()
    cart_badge = page.locator('[data-test="shopping-cart-badge"]')
    expect(cart_badge).to_have_text(str(items_to_add))

def test_remove_single_item_from_cart(set_up_tear_down)->None:
    page = set_up_tear_down
    login_p = LoginPage(page)
    product_p = login_p.do_login(
        credentials={"username": "standard_user", "password": "secret_sauce"})
    expect(page.locator(".title")).to_have_text("Products")
    product_p.click_single_item()
    cart_badge = page.locator('[data-test="shopping-cart-badge"]')
    expect(cart_badge).to_have_text("1")
    product_p.click_single_item()
    expect(cart_badge).not_to_be_visible()

def test_remove_multiple_items_from_cart(set_up_tear_down)->None:
    page = set_up_tear_down
    login_p = LoginPage(page)
    login_p.do_login(credentials={"username": "standard_user", "password": "secret_sauce"})
    expect(page.locator(".title")).to_have_text("Products")
    product_cards = page.locator('.inventory_item')
    items_to_add = 5


    for i in range(items_to_add):
        card = product_cards.nth(i)
        add_btn = card.locator('button[data-test^="add-to-cart-"]')

        add_btn.scroll_into_view_if_needed()
        expect(add_btn).to_be_visible()
        add_btn.click()

    cart_badge = page.locator('[data-test="shopping-cart-badge"]')
    expect(cart_badge).to_have_text("5")

    for i in range(int(cart_badge.inner_text())):
        card = product_cards.nth(i)
        add_btn = card.locator('button[data-test^="remove-"]')

        add_btn.scroll_into_view_if_needed()
        expect(add_btn).to_be_visible()
        add_btn.click()

    expect(cart_badge).not_to_be_visible()




























