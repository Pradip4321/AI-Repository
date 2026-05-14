from playwright.sync_api import Page


class HomePage:
   
    def __init__(self, page: Page):
        self.page = page
        # Locators
        self.search_box = "searchbox, name=\"Search Amazon.in\""
        self.go_button = "button, name=\"Go\""
    
    def click_search_box(self):
        """Click on the search box"""
        self.page.get_by_role("searchbox", name="Search Amazon.in").click()
    
    def search_product(self, product_name: str):
        """Search for a product"""
        self.page.get_by_role("searchbox", name="Search Amazon.in").fill(product_name)
    
    def click_go_button(self):
        """Click the Go/Search button"""
        self.page.get_by_role("button", name="Go", exact=True).click()
    
    def search(self, product_name: str):
        """Complete search flow"""
        self.click_search_box()
        self.search_product(product_name)
        self.click_go_button()

        
