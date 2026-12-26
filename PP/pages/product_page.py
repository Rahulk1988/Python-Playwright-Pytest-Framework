from pages.base_page import BasePage


class ProductPage(BasePage):

    def __init__(self, page):
        super().__init__(page)

        self.product_title = page.locator(
            "#productTitle"
        )

        self.add_to_cart_button = page.locator(
            "#add-to-cart-button"
        )

    def verify_product_details(self):

        return self.product_title.is_visible()

    def get_product_name(self):

        return self.product_title.inner_text().strip()

    def add_product_to_cart(self):

        self.add_to_cart_button.click()