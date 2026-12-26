def test_09_verify_cart_page(cart_page):

    assert cart_page.verify_cart_page(), \
        "Cart page is not displayed"


def test_10_verify_checkout_button(cart_page):

    assert cart_page.checkout_button.is_visible(), \
        "Checkout button is not visible"