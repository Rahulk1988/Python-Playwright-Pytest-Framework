from pages.base_page import BasePage


class CartPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.cart_button = page.locator(
            "#nav-cart"
        )

        self.cart_items = page.locator(
            '[data-name="Active Items"]'
        )

        self.checkout_button = page.locator(
            'input[name="proceedToRetailCheckout"]'
        )

    def open_cart(self):

        self.cart_button.click()

    def verify_cart_page(self):

        return self.page.locator(
            "#sc-active-cart"
        ).is_visible()

    def proceed_to_checkout(self):

        self.checkout_button.click()