'''

登录页面元素管理,元素定位方式管理
'''
from selenium.webdriver.common.by import By
from until.browser import Brower
class LoginPage():
    login1=(By.XPATH,'//*[@id="site-topbar"]/div/div[2]/ul/li[3]/a') #首页登录按钮
    username=(By.ID,'loginAccount')#用户名输入框
    password=(By.ID,'loginPassword')  #密码输入框
    loginbutton=(By.XPATH,'//*[@id="user-login-form"]/div[4]/div/button[1]')  #会员登录按钮
    def click_login1(self,browserInit):
        browserInit._click(LoginPage.login1)
    def username_input(self,browserInit,username):
        # self.driver.find_element(*LoginPage.username).send_keys(username)
        browserInit._send_keys(LoginPage.username,username)
    def password_input(self,browserInit,password):

        # self.driver.find_element(*LoginPage.password).send_keys(password)
        browserInit._send_keys(LoginPage.password,password)
    def click_loginbutton(self,browserInit):

        #self.driver.find_element(*LoginPage.loginbutton).click()
        browserInit._click(LoginPage.loginbutton)
    def login(self,browserInit,username,password):
        self.click_login1(browserInit)
        self.username_input(browserInit,username)
        self.password_input(browserInit,password)
        self.click_loginbutton(browserInit)