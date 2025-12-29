import self
from playwright.sync_api import Page
from pytest_playwright.pytest_playwright import page


class ProductListPage:
    def __init__(self, page):
        self._page = page
        self._line_navigation = page.locator("//button[@id='react-burger-menu-btn']")
        self._logout_btn = page.locator("//a[@id='logout_sidebar_link']")
        self._item1 = page.locator("//button[contains(@id, 'sauce-labs-backpack')]")

        self._item2 = page.locator("//button[@id='add-to-cart-sauce-labs-bike-light']")
        self._item3 = page.locator("//button[@id='add-to-cart-sauce-labs-bolt-t-shirt']")
        self._item4 = page.locator("//button[@id='add-to-cart-sauce-labs-fleece-jacket']")
        self._add_to_cart_icon = page.locator("//a[@class='shopping_cart_link']")
        self._all_items_btn = page.locator("//a[@id='inventory_sidebar_link']")
        self._about_btn = page.locator("//a[@id='logout_sidebar_link']")
        self._reset_app_state = page.locator("//a[@id='reset_sidebar_link']")
        self._navigate_to_filter_icon = page.locator("//span[@class='select_container']/child::select[@class='product_sort_container']")
        ## selecting from dropdown ## don't directly use locators instead use select
        self._filter_select = page.locator("select.product_sort_container")
        self._active_filter_option = page.locator("span[data-test='active-option']")
        self._single_item_btn = page.locator("//button[starts-with(@id, 'add-to-cart-sauce') or starts-with(@id, 'remove-sauce')]")

    def click_line_navigation(self):
        self._line_navigation.click()

    def click_logout_btn(self):
        self._logout_btn.click()

    def click_single_item(self):
        self._item1.click()

    def click_multiple_items(self):
        self._item1.click()
        self._item2.click()
        self._item3.click()
        self._item4.click()

    def click_add_to_cart_icon(self):
        self._add_to_cart_icon.click()

    def click_all_items_btn(self):
        self._all_items_btn.click()

    def click_about_btn(self):
        self._about_btn.click()

    def click_reset_app_state(self):
        self._reset_app_state.click()

    def click_filter_icon(self):
        self._navigate_to_filter_icon.click()

    def click_filter_high_to_low(self):
        self._filter_select.select_option("hilo")

    def click_filter_low_to_high(self):
        self._filter_select.select_option("lohi")

    def click_filter_a_to_z(self):
        self._filter_select.select_option("az")

    def click_filter_z_to_a(self):
        self._filter_select.select_option("za")

    def click_single_item_btn(self):
        self._single_item_btn.click()
