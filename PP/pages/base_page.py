class BasePage:

    def __init__(self, page):
        self.page = page

    def navigate(self, url):
        self.page.goto(url)

    def click_element(self, locator):
        locator.click()

    def enter_text(self, locator, text):
        locator.fill(text)

    def get_text(self, locator):
        return locator.inner_text()

    def is_visible(self, locator):
        return locator.is_visible()

    def get_title(self):
        return self.page.title()
    