import pytest
from playwright.sync_api import sync_playwright
from pages.home_page import HomePage
from pages.search_page import SearchPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pathlib import Path


@pytest.fixture(scope="session")
def browser():

    with sync_playwright() as p:

        browser = p.chromium.launch(
            headless=False,
            slow_mo=300
        )

        yield browser

        browser.close()


@pytest.fixture(scope="function")
def context(browser):
	context = browser.new_context()
	yield context
	context.close()


@pytest.fixture(scope="function")
def page(context):
	page = context.new_page()
	page.set_default_timeout(15000)
	yield page
	page.close()

@pytest.fixture(scope="function")
def home_page(page):

    home = HomePage(page)

    home.open_home_page()

    yield home


@pytest.fixture(scope="function")
def search_page(home_page):

    home_page.search_product("Laptop")

    search = SearchPage(home_page.page)

    yield search


@pytest.fixture(scope="function")
def product_page(search_page):

    search_page.open_first_product()

    product = ProductPage(search_page.page)

    yield product


@pytest.fixture(scope="function")
def cart_page(product_page):

    product_page.add_product_to_cart()

    cart = CartPage(product_page.page)

    cart.open_cart()

    yield cart


PROJECT_ROOT = Path(__file__).resolve().parent
SCREENSHOT_DIR = PROJECT_ROOT / "screenshots"

SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.failed and report.when in ("setup", "call"):

        page = item.funcargs.get("page")

        if page and not page.is_closed():

            screenshot_path = (
                SCREENSHOT_DIR / f"{item.name}_{report.when}.png"
            )

            try:
                page.screenshot(
                    path=str(screenshot_path),
                    full_page=True
                )

                print(f"\nScreenshot saved: {screenshot_path}")

            except Exception as error:
                print(f"Screenshot failed: {error}")
