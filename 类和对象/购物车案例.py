#两个类 购物车 和商品
#商品类 信息 名称 价格 数量
class Goods :
    def __init__(self,name,price,number):
        self.name = name
        self.price = price
        self.number = number
    #重新定义输出方式
    def __str__(self):
        return f"商品名称:{self.name} 商品价格:{self.price} 商品数量{self.number}"
    def update1(self,price= None,number= None):
        if price is not None:
            self.price = price
        if number is not None:
            self.number = number

#购物车类 以商品为信息
class BuyCarSystem:
    version= "1.0"
    name= "购物车系统"


    def __init__(self):
        self.goods = []
    def __str__(self):
        return

    #1,添加购物车
    def buy(self):
        name= input("商品名称")
        try:
            for goods in self.goods:
                if goods.name == name:
                    print(f"❌ 商品{name}已存在，无需重复添加！")
                    return
            price = float(input("价格"))
            number = int(input("数量"))
            self.goods.append(Goods(name, price, number))
            print("成功添加")
            return
        except ValueError:
            print("请重新填写数据")
            return
    #2.修改购物车
    def update ( self):
        name = input("商品名称")
        for goods in self.goods:
            if goods.name == name:
                price = float(input("价格"))
                number = int(input("数量"))
                goods.update1(price, number)
                print("修改完成")
                return

        print("未找到")
        return
    #3.删除购物车
    def delete ( self):
        name = input("商品名称")
        for goods in self.goods:
            if goods.name == name:
                self.goods.remove(goods)
                print("完成删除")
                return
        print("商品不存在")
        return
    #4.查询购物车
    def select (self):
        if self.goods == []:
            print("空购物车")
        else:
            for goods in self.goods:
                print(goods)
            return

    #运行
    def run(self):
        print(f"欢迎进入{BuyCarSystem.name},版本{BuyCarSystem.version}")
        print("# # # # # # # # # # # # # # # # # # # # # # # # # #            # # # # # # # # # #")
        print("# 1.添加购物车    2.修改购物车    3.删除购物车       4.查询购物车    5.退出系统  #")
        print("# # # # # # # # # # # # # # # # # # # # # # # # # # # # # #           # # # # #  #")

        while True:
            choice = input("请输入功能")
            try:
                match choice:
                    case "1":
                        self.buy()
                    case "2":
                        self.update()
                        continue
                    case "3":
                        self.delete()
                        continue
                    case "4":
                        self.select()
                        continue
                    case "5":
                        print("拜拜")
                        break
                    case _:
                        print("重新输入")
                        continue
            except ValueError:
                print("数据错误")
                continue
            except Exception:
                print("错误")





#测试运行
if __name__ == "__main__":
    run= BuyCarSystem()
    run.run()