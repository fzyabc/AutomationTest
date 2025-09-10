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
import xlrd,openpyxl
class ExcelWR():
    def __init__(self,filepath):
        self.filepath=filepath
        self.excel=xlrd.open_workbook(self.filepath)

    def readEx(self):
        datas = []  # 定义一个空列表

        for sheet_name in self.excel.sheet_names():
            sheet=self.excel.sheet_by_name(sheet_name)
            rows, cols = sheet.nrows, sheet.ncols
            for i in range(1,rows):
              value=sheet.row_values(i)

              datas.append(value)
        return datas



    def write(self):
        pass
if __name__ == '__main__':

    E=ExcelWR(filepath=r'D:\python数据\testcase.xlsx')
    caseDatas=E.readEx()