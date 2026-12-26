
from pages.base_page import BasePage


class SearchPage(BasePage):

    def __init__(self, page):

        super().__init__(page)

        self.search_results = page.locator(
            '[data-component-type="s-search-result"]'
        )

        self.first_product = page.locator(
            '[data-component-type="s-search-result"] h2 a'
        ).first

    def verify_search_results(self):

        self.search_results.first.wait_for(
            state="visible",
            timeout=60000
        )

        return self.search_results.count() > 0

    def get_first_product_name(self):

        results = self.page.locator(
         '[data-component-type="s-search-result"]'
        )

        print("Total results:", results.count())

        first_result = results.first

        print("First result HTML:")
        print(first_result.inner_html())

        print("H2 count:", first_result.locator("h2").count())
        print("Anchor count:", first_result.locator("a").count())

        self.page.screenshot(
            path="search_results_debug.png",
            full_page=True
        )

        return "Debug completed"

    def open_first_product(self):

        self.first_product.wait_for(
            state="visible",
            timeout=60000
        )

        self.first_product.click()
