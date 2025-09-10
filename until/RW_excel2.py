'''读取excel文件类和方法的封装
场景1：把接口测试用例的数据  参数化写道一个excel表格
       1.读取所有excel数据，组装成什么样的数据类型
       [
          (一个用例),
          (第二个个用例)
          ('admin','123456')

       ]

              [
          [一个用例],
          [第二个个用例]

       ]

       [
          {"username":"admin"
            "password":123456
           },
          {},
          {}


       ]
       2.ddt数据驱动
         把excel表格每一行数据都转化成用例

'''
import json

import xlrd,openpyxl
class ExcelWR():
    def __init__(self,filepath):
        self.filepath=filepath
        self.excel=openpyxl.load_workbook(self.filepath)
        self.book=openpyxl.load_workbook(self.filepath)

    def filter_cases(all_cases, mode, cases):
        """过滤用例"""
        result = []  # 存放筛选后的用例

        if mode == 1:  # 单个
            # 只返回 caseId 等于 cases[0] 的用例
            for c in all_cases:
                if int(c.get("caseId")) == cases[0]:
                    result.append(c)
            return result

        elif mode == 2:  # 指定多个
            # 返回 caseId 在 cases 这个列表里的所有用例
            for c in all_cases:
                if int(c.get("caseId")) in cases:
                    result.append(c)
            return result

        elif mode == 3:  # 区间
            # 返回 caseId 在 [start, end] 之间的用例
            start, end = cases
            for c in all_cases:
                if start <= int(c.get("caseId")) <= end:
                    result.append(c)
            return result

        else:
            # 如果 mode 不是 1/2/3，就返回所有用例
            return all_cases
    def readEx(self,return_type="list",sheet_name=None,sheet_names=None):
        datas = []  # 定义一个空列表
        # 选择要读取的工作表
        if sheet_name:  # 兼容老用法（单个表）
            sheets = [self.excel[sheet_name]]
        elif sheet_names:  # 指定多个表
            sheets = [self.excel[name] for name in sheet_names if name in self.excel.sheetnames]
        else:  # 不传就默认所有表
            sheets = [self.excel[s] for s in self.excel.sheetnames]
        for sheet in sheets:
            rows = list(sheet.rows)
            if not rows:#空表
                continue
            headers = [cell.value for cell in rows[0]]  # 第一行表头
            for row in rows[1:]:
              values = [cell.value for cell in row]

              if return_type == "list":
                  datas.append(values)
              elif return_type == "tuple":
                  datas.append(tuple(values))
              elif return_type == "dict":
                  datas.append(dict(zip(headers, values)))
              else:
                  raise ValueError("return_type 只能是 list / tuple / dict")
        return datas

    def get_ddt_data(self, sheet_name=None,sheet_names=None):
        """
        专门给 ddt 用的数据格式
        默认读取所有 sheet，并转成字典列表
        用法：@data(*E.get_ddt_data("Sheet1"))
        """
        return self.readEx(return_type="dict", sheet_name=sheet_name,sheet_names=sheet_names)

    def write(self,name,value):
        '''把提取的变量写道最后一个工作表
    写入公共变量:
    - 如果变量名已存在，则更新对应的值
    - 如果变量名不存在，则追加写入

        '''
        sheet=self.book['公共变量']
        found=False
        # 遍历第一列，查找是否已有该变量名
        for row in range(1,sheet.max_row+1):
            cell_value=sheet.cell(row=row,column=1).value
            if cell_value is None:  #  如果整行被清空，跳过
                continue
            if cell_value==name:
        #更新变量值
                 sheet.cell(row=row,column=2).value=value
                 found=True
                 break
        if not found:
           sheet.append([name,value])
        self.book.save(self.filepath)
    def read_tiqu(self,name):
        sheet=self.excel['公共变量']
        for i in range(1,sheet.max_row+1):
            value=sheet.cell(row=i,column=1).value#获取每一行第一列的值
            if value==name:
                return sheet.cell(row=i,column=2).value

if __name__ == '__main__':

    E=ExcelWR(filepath=r'D:\python代码\project\fzy_frame\config\testcase.xlsx')
    caseDatas=E.readEx()
    print(caseDatas)