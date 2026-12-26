
from pages.base_page import BasePage


class HomePage(BasePage):

    URL = "https://www.amazon.in/"

    def __init__(self, page):
        super().__init__(page)

        self.search_box = page.locator(
            "#twotabsearchtextbox"
        )

        self.search_button = page.locator(
            "#nav-search-submit-button"
        )

    def open_home_page(self):
        self.page.goto(
             self.URL,
             wait_until="domcontentloaded",
             timeout=60000
        )

    # Wait until Amazon's search box is available
        self.search_box.wait_for(
            state="visible",
            timeout=60000
        )

        print("Amazon home page loaded:", self.page.url)

    def verify_home_page(self):

        return self.search_box.is_visible()

    def search_product(self, product_name):

        self.search_box.fill(product_name)

        with self.page.expect_navigation(
            wait_until="domcontentloaded",
            timeout=60000
        ):
            self.search_button.click()

        print("Search URL:", self.page.url)
