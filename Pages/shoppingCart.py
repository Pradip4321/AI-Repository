from playwright.sync_api import Page, expect


class ShoppingCartPage:
    """Page Object for Amazon Shopping Cart Page"""
    
    def __init__(self, page: Page):
        self.page = page
        # Locators
        self.cart_link = "link, name=\"items in cart\""
    
    def click_cart(self):
        """Click on the shopping cart"""
        self.page.get_by_role("link", name="items in cart").click()
    
    def verify_product_in_cart(self, product_name: str): 
        """Verify that a product is visible in the cart"""
        product_locator = self.page.get_by_role("link", name=product_name, exact=True)
        expect(product_locator).to_be_visible()
    
    def verify_iphone_in_cart(self):
        """Verify iPhone 16 Plus is visible in the cart"""
        iphone_text = "Apple iPhone 16 Plus 128 GB: 5G Mobile Phone with Camera Control, A18 Chip and a Big Boost in Battery Life. Works with AirPods; Black"
        self.verify_product_in_cart(iphone_text)
