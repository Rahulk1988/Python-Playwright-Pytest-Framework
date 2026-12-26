def test_01_verify_home_page(home_page):

    print("URL:", home_page.page.url)

    print("TITLE:", home_page.page.title())

    home_page.page.screenshot(
        path="screenshots/amazon_home_debug.png",
        full_page=True
    )

    assert home_page.verify_home_page(), \
        "Amazon home page is not displayed"