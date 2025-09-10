from until.browser import Brower
from selenium.webdriver.common.by import By
class SearchPage():
    input=(By.CLASS_NAME,'search-text')
    button=(By.CLASS_NAME,'search-btn')
    goods=(By.XPATH,'/html/body/div[4]/div[2]/div[2]/div/div[1]/ul/li/div/div[1]/a/img')
    def search_input(self,browserInit,input):
        browserInit._send_keys(SearchPage.input,input)
    def search_button(self,browserInit):
        browserInit._click(SearchPage.button)
    def goods_click(self,browserInit):
        "document.get"
        browserInit._click(SearchPage.goods)
    def search(self,browserInit,search_name):
        self.search_input(browserInit,search_name)
        self.search_button(browserInit)
        self.goods_click(browserInit)

