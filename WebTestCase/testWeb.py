from po.loginpage import LoginPage
from po.searchpage import SearchPage
from po.shoppingcarpage import ShoppingPage
class TestCase(SearchPage,ShoppingPage):
    '''基于pytest框架TestCase是用例类   不能有__init__方法'''
    def test_search(self,browserInit):

        self.search(browserInit,'手机')
        print('web自动化用例01')