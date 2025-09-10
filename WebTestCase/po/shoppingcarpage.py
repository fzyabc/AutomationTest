from selenium.webdriver.common.by import By
from until.browser import Brower
class ShoppingPage():
    shopping=(By.ID,'add_cart_submit')
    def switch_win(self,browserInit):
        browserInit.switch_windows()
    def addshopping(self,browserInit):
        self.switch_win(browserInit)
        browserInit._click(ShoppingPage.shopping)
