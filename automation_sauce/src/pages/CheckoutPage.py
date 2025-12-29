class CheckoutPage:
    def __init__(self, page):
        self.page = page
        self._ch_firstname = page.locator("//input[@id='first-name']")
        self._ch_lastname = page.locator("//input[@id='last-name']")
        self._zipcode = page.locator("//input[@id='postal-code']")
        self._continue_btn = page.locator("//input[@id='continue']")
        self._cancel_btn = page.locator("//button[@id='cancel']")
        self._empty_error_message = page.locator("//div[@class='error-message-container error']")
        self._finish_btn = page.locator("//button[@id='finish']")

    def input_firstname(self,f_name):
        self._ch_firstname.fill(f_name)

    def input_lastname(self,l_name):
        self._ch_lastname.fill(l_name)

    def input_zipcode(self,z_code):
        self._zipcode.fill(z_code)

    def click_continue_btn(self):
        self._continue_btn.click()

    def click_cancel_btn(self):
        self._cancel_btn.click()

    def click_finish_btn(self):
        self._finish_btn.click()

    def enter_valid_credentials(self,credentials_ch):
        self.input_firstname(credentials_ch["firstname"])
        self.input_lastname(credentials_ch["lastname"])
        self.input_zipcode(credentials_ch["zipcode"])


