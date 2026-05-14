from playwright.sync_api import Page
from Pages.loginPage import LoginPage
from Pages.home import HomePage
from Pages.results import ResultsPage
from Pages.shoppingCart import ShoppingCartPage


def test_amazon_shopping_flow(page: Page) -> None:
    """
    Test Case: Complete Amazon shopping flow
    - Login to Amazon
    - Search for iPhone
    - Filter results
    - Verify product in shopping cart
    """
    
    # Initial setup
    page.locator("body").click()
    page.goto("https://www.amazon.in/")
    
    # Initialize Page Objects
    login_page = LoginPage(page)
    home_page = HomePage(page)
    results_page = ResultsPage(page)
    shopping_cart_page = ShoppingCartPage(page)
    
    # Login Page Actions
    login_page.login("7030151528", "Prad!p@123")
    
    # Home Page Actions
    home_page.search("iphone")
    
    # Results Page Actions
    results_page.click_first_filter()
    
    # Shopping Cart Actions
    shopping_cart_page.click_cart()
    shopping_cart_page.verify_iphone_in_cart()
   