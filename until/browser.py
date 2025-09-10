'''等待时间，切换frame，切换窗口，错误截图，js
浏览器基础类

'''
import allure
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions  as EC
class Brower():
    def __init__(self,driver):
        self.driver=driver
        self.driver.get('http://43.134.3.188:8082/shop-user')
        self.driver.maximize_window()
    def yinshiwait(self,loc):
        '''元素定位操作之前加个隐式等待shijian
        loc:元素定位的方式和值，元组
        ele就是整个元素对象
        '''
        try:
            ele=WebDriverWait(self.driver,6).until(EC.visibility_of_element_located(loc))
            return ele
        except:
            self.jietu()

        return ele
    def _send_keys(self,loc,value):
        '''元素输入方法'''
        self.yinshiwait(loc).send_keys(value)
        '''元素点击方法'''
    def _click(self,loc):
        self.yinshiwait(loc).click()
        '''切换窗口'''
    def switch_windows(self):
        windows=self.driver.window_handles
        self.driver.switch_to.window(windows[-1])
        '''通过id,name切换frame'''
    def switch_frame(self,framename):
        self.driver.switch_to.frame(framename)
        '''通过用WebElement对象来切换frame'''
    def switch_frame_tag(self,tagname):
        self.driver.find_element_by_tag_name(tagname)
    def execute_js(self,script,*args):
        '''
        执行js语句
        :param script:  js语句
        :param args:   可选参数，如element对象
        :return:  js执行结果
        '''
        return self.driver.execute_script(script,*args)
    def jietu(self):
        file_name='/error.jpg'
        self.driver.save_screenshot(file_name)
        with open(file_name,mode='rb') as file:
            f=file.read()
        allure.attach(f,'test',allure.attachment_type.JPG)