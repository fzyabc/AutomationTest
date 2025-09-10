
import unittest
from ddt import ddt,data,unpack,file_data
     #接口自动化的数据，来源于yaml文件，或者一个excel文件
from until.RW_excel2 import ExcelWR
from until.HttpRequest import HttpRequest
from until.tool import filter_cases
from until.logs import logger
RUN_MODE = 2
RUN_CASES = [1,7]
E=ExcelWR(filepath=r'D:\python代码\project\fzy_frame\config\testcase.xlsx')
all_cases=E.readEx(return_type='dict',sheet_names=['项目1'])
caseDatas =filter_cases(all_cases, RUN_MODE, RUN_CASES)

@ddt #1代表这个类里面的测试用例需要用到ddt数据驱动
class Test(unittest.TestCase):
        '''测试用例类：本地服务接口项目'''
        @classmethod
        def setUpClass(self) -> None:
           self.s=HttpRequest()

        # @file_data(r'D:\python代码\project\fzy_frame\config\apiData.yaml')
        @data(*caseDatas)
        def test04(self,case): #3定义变量接收数据
            '''登录用例:正确的用户名和密码\
            支持post接口：json传参（字典类型）
            支持get类型：params传参（字典类型）
            支持form表单类型  data传参

            '''
            # print(caseDatas)
            url=case['url']
            apiName = case['apiName']
            args=case['args']
            method=case['method']
            rheaders=case['headers']
            # print(apiName,args)
            tiqu=case['tiqu']
            url_path='{}/{}'.format(url,apiName)
            valiate=case['valiate']

            res=self.s.sendRequest(url_path=url_path,method=method,args=args,rheaders=rheaders,tiqu=tiqu,valiate=valiate)

            # print(res)

            self.assertTrue(res[1])
        '''新增用户'''

        # @file_data(r'D:\python代码\project\fzy_frame\config\apiData.yaml')
        # def test04(self):
        #     url_login = 'http://127.0.0.1:7001/api/qingfeng/users'
        #     res = self.s.request(url=url_login, method='post', json=users)

if __name__ == '__main__':
        unittest.main()
