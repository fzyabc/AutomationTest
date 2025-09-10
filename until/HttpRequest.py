import json

import requests

from until.RW_excel2 import ExcelWR
from until.tool import contains_string
from until.tool import *
E=ExcelWR(filepath=r'D:\python代码\project\fzy_frame\config\testcase.xlsx')

class HttpRequest():
    def __init__(self):
        '''所有用例的前置操作：创建一个会话，统一设置headers参数'''
        self.s = requests.session()
        self.s.auth = ('admin', '123456')
        self.contType={
            "Token": "qingfengtest",
            "Content-Type":"application/json"}
        self.init_headers(self.contType)
    def init_headers(self,h):
        self.s.headers.update(h)
    def args_loads(self,args):
        '''替换参数里面的公共变量，{{}}

        :return 返回替换之后的参数
        '''
        for key,value in args.items():
            if isinstance(value,str):#判断一个数据类型(参数，参数类型)
              if value.startswith('{{') and value.endswith('}}'):
                name=value.split('{{')[1].split('}}')[0]
                args[key]=E.read_tiqu(name)
        return args

    def extract_value(self, data, path):
        """
        根据路径提取嵌套 JSON 的值
        path 形如 "data.user.token"
        """
        keys = path.split(".")
        value = data
        for key in keys:
            if isinstance(value, dict):
                value = value.get(key)
            elif isinstance(value, list):
                try:
                    index = int(key)  # 如果是数字，说明取列表下标
                    value = value[index]
                except (ValueError, IndexError):
                    return None
            else:
                return None
        return value
    def sendRequest(self,url_path,method,valiate,args,rheaders=None,tiqu=None):
        '''
        支持post接口测试:支持form表单类型，json类型
        支持get接口测试：params传参

        '''
        rheaders=self.json_dict(rheaders)
        rheaders = self.args_loads(rheaders)
        self.init_headers(rheaders)
        args=self.json_dict(args)  #入参为python的字典类型，刚好是get/formdata的类型
        args=self.args_loads(args)
        #入参类型为json时，通过data提交数据，需要把入参转化为json字符串
        if rheaders and 'application/json' in rheaders.values():
            args=json.dumps(args)
        if rheaders and 'application/x-www-form-urlencoded' in rheaders.values():
            self.init_headers({'Content-Type':"application/x-www-form-urlencoded"})
        res=self.s.request(url=url_path,method=method,params=args,data=args)
        print(res.request.body)
        self.init_headers(self.contType)
        response=res.json()
        if tiqu:
            # print('开始提取变量{}'.format(tiqu,response[tiqu]))
            # tiqu_name=tiqu
            # tiqu_value=response[tiqu]
            # print(tiqu_name)
            # print(tiqu_value)
            #写到excel表格
            tiqu_value = self.extract_value(response, tiqu)
            print(f"开始提取变量 {tiqu} → {tiqu_value}")
            if tiqu_value is not None:
                E.write(tiqu, tiqu_value)
        '''断言方法：参数，预期结果，实际结果'''
        result=self.duanyan(valiate,response)

        return response,result
    def json_dict(self,args):
        '''json字符串和字典的转换'''
        if args:
            args = json.loads(args)
            # 入参类型为json的时候，通过data提交数据，需要把入参转化为json字符串
            return args
    def duanyan(self,yuqi,shiji):
        '''断言：需要一个结果，一个返回值
        True:代表断言成功
        False：代表断言失败
        '''
        # Excel 里如果写的是字符串，先尝试转成 dict
        print("预期校验字段：", yuqi)
        print("实际返回数据：", shiji)
        if isinstance(yuqi, str):
            try:
                yuqi_dict = json.loads(yuqi)  # 能转说明是 JSON
                return json_value_check(yuqi_dict, shiji)
            except json.JSONDecodeError:
                # 转不了就当成普通字符串，走模糊匹配
                return contains_string(yuqi, shiji)

        else:
            yuqi=self.json_dict(yuqi)
            res=json_value_check(yuqi,shiji)


        return res

