from playwright.sync_api import Page, Locator

2qygwygqywq
class ResultsPage:
    """Page Object for Amazon Search Results Page"""
    
    def __init__(self, page: Page):
        self.page = page
        # Locators
        self.first_filter_option = "#a-autoid-3-announce"
    
    def click_first_filter(self):
        """Click on the first filter option (Apple brand filter for iPhone)"""
        self.page.locator(self.first_filter_option).click()
    
    def select_product_filter(self, filter_locator: str):
        """Select a specific product filter"""
        self.page.locator(filter_locator).click()
