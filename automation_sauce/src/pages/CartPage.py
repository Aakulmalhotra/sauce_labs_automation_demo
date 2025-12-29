class CartPage:
    def __init__(self, page):
        self.page = page
        self._card_items = page.locator("//div[@class='cart_item_label']")
        self._removed_items = page.locator("//div[@class='removed_cart_item']")
        self._cart_items_header = page.locator("//div[@class='cart_list']")
        self._cart_items_footer = page.locator("//div[@class='cart_footer']")
        self._continue_shopping_btn = page.locator("//button[@id='continue-shopping']")
        self._checkout_btn = page.locator("//button[@id='checkout']")

    def click_continue_shopping_btn(self):
        self._continue_shopping_btn.click()

    def click_checkout_btn(self):
        self._checkout_btn.click()


