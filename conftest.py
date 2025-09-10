'''开始web自动化
1.前置操作：打开浏览器
'''
import selenium
import pytest
from selenium import webdriver
from until.browser import Brower
from WebTestCase.po.loginpage import LoginPage
@pytest.fixture()
def browserInit():
    '''
    打开浏览器，登录
    '''
    driver=webdriver.Chrome()

    browser=Brower(driver)#浏览器对象
    # browser._send_keys(LoginPage.username,'xiaofeng')
    # browser._send_keys(LoginPage.password,'12345678')
    # browser._click(LoginPage.loginbutton)

    return browser
@pytest.fixture()
def browserInit_login(browserInit):
    login_page=LoginPage()
    login_page.login(browserInit,'xiaofeng',12345678)
    return browserInit





