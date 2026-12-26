import pytest
from pages.home_page import HomePage
from pages.search_page import SearchPage


def test_02_search_product(search_page):

    assert search_page.verify_search_results(), \
        "Search results are not displayed"


def test_03_verify_search_results_count(search_page):

    count = search_page.search_results.count()

    assert count > 0, \
        "No products found"


def test_04_verify_first_product_name(search_page):

    product_name = search_page.get_first_product_name()

    assert len(product_name) > 0, \
        "Product name is empty"


@pytest.mark.parametrize(
    "product_name",
    ["Laptop", "Mobile", "Headphones"]
)
def test_05_search_multiple_products(page, product_name):

    home = HomePage(page)

    home.open_home_page()

    home.search_product(product_name)

    search = SearchPage(page)

    assert search.verify_search_results(), \
        f"No results found for {product_name}"