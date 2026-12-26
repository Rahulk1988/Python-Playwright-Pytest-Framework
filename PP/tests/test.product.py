def test_06_open_product(product_page):

    assert product_page.verify_product_details(), \
        "Product details page is not displayed"


def test_07_verify_product_title(product_page):

    title = product_page.get_product_name()

    assert title != "", \
        "Product title is missing"


def test_08_verify_add_to_cart_button(product_page):

    assert product_page.add_to_cart_button.is_visible(), \
        "Add to cart button is not visible"