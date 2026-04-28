from abc import ABC, abstractmethod
import json

from streamlit import login


class Books:
    def __init__(self,id,name,author,number):
        self.id= id
        self.name= name
        self.author= author
        self.number= number
        self.__usednumber= number
    def __str__(self):
        return f"编号{self.id} 名字{self.name} 作者{self.author} 还有{self.__usednumber},总数{self.number}"
    #借出
    def jiechu (self):
        if self.__usednumber> 0:
            self.__usednumber -= 1
            return True
        else:
            return False
    #还 回
    def huanhui(self):
        self.__usednumber += 1
    #获取数量
    def get_number(self):
        return self.__usednumber
class Meber( ABC):
    def __init__(self,id,name,password):
        self.id= id
        self.name= name
        self.__password= password
        self.__books= []
        self.__booknumber= len(self.__books)



    # 获取密码
    def get_password(self):
        return self.__password
    #获取借书
    def get_books(self):
        return self.__books
    #添加借书
    def add_books(self,book: Books):
        if len(self.__books)>self.get_books_number():
            print("借书数量已达上限")
            return  False
        if book.jiechu():
            self.__books.append(book)
            print("借书成功")
            return True
        else:
            print("借书失败")
            return False
    def return_books(self,book: Books):
        if book in self.__books:
            book.huanhui()
            self.__books.remove(book)
            print("还书成功")
            return True
        else:
            print("还书失败")
            return False

#获取借书数量
    @abstractmethod
    def get_books_number(self)-> int:
        pass
#普通用户类
class NormalMember(Meber):
    def get_books_number(self)-> int:
        return 3
    #vip类
class VipMember(Meber):
    def __init__(self,id,name,password,vip_level):
        super().__init__(id,name,password)
        self.vip_level= vip_level
    def get_books_number(self)-> int:
        return 6+self.vip_level

class BookSystem:
    def __init__(self):
        self.books= {}
        self.members= {}
        self.culmember: Meber|None= None
        self.loadbooks()
        self.loadmembers()

    def loadbooks(self):
        with open("date/books.json","r",encoding="utf-8") as f:
            books= json.load(f)
            for book in books:
                self.books[book["编号"]]= Books(book["编号"],book["标题"],book["作者"],book["数量"])
            print("加载图书成功")
    def loadmembers(self):
        with open("date/members.json","r",encoding="utf-8") as f:
            members= json.load(f)
            for member in members:
                if member["卡号"].startswith("N"):
                    self.members[member["卡号"]]= NormalMember(member["卡号"],member["姓名"],member["密码"])
                elif member["卡号"].startswith("V"):
                    self.members[member["卡号"]]= VipMember(member["卡号"],member["姓名"],member["密码"],member["会员等级"])
            print("加载会员成功")

    def login(self):
        while True:
            id= input("\n请输入会员卡号：")

            if id in self.members.keys():
                password = input("请输入密码：")
                if self.members[id].get_password()== password:
                    self.culmember= self.members[id]
                    print("登录成功")
                    return  True
                else:
                    print("密码错误")
            else:
                print("会员不存在")
    def run(self):
        if self.login() :
            while True:
                choice= input("1.借书 2.还书 3.查看借阅 4.退出")
                match choice:
                    case "1":
                        self.jieshu ()
                    case "2":
                        self.huanshu ()
                    case "3":
                        self.chakanjieshu ()
                    case "4":
                        print("退出系统")
                        break
                    case _:
                        print("输入错误")
    def jieshu (self):
        print("\n请选择要借阅的图书：")
        for book in self.books.values():
            print(book)
        id= input("请输入要借阅的图书编号：")
        if id in self.books.keys():
            book= self.books[id]
            if self.culmember.add_books(book):
                print(f"借阅成功，还剩{book.get_number()}本")
            else:
                print("借阅失败")
        else:
            print("图书不存在")





    def huanshu (self):
        print("\n请选择要归还的图书：")
        for book in self.culmember.get_books():
            print(book)
        id = input("请输入要归还的图书编号：")
        if id in self.books.keys():
            book= self.books[id]
            if self.culmember.return_books(book):
                print(f"还书成功，还剩{book.get_number()}本")
            else:
                print("还书失败")
        else:
            print("图书不存在")







    def chakanjieshu (self):
        if len(self.culmember.get_books())== 0:
            print("没有借阅图书")
        else:
            books= self.culmember.get_books()
            for book in books:
                print(f"编号{book.id},名字{book.name}")











if __name__== "__main__":
    booksystem= BookSystem()
    booksystem.run()








