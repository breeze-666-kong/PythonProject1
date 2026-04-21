print("欢迎使用购物车管理系统 ~")

# 初始化购物车，用字典存储商品:数量
cart = {}

# 菜单字符串
menu = """
############ 购物车系统 ############
#          1. 添加购物车          #
#          2. 修改购物车          #
#          3. 删除购物车          #
#          4. 查询购物车          #
#          5. 退出购物车          #
##################################
"""
print(menu)
while True:
    num= input("请输入功能(1-5)")
    match num:
        case "1":
           name= input("商品名")
           price= float(input("价格"))
           num= int(input("数量"))
           if name not in cart.keys():
                cart[name]={price:num}
                print("添加成功")
                continue
           else:
               print("已经存在")
               continue
        case "2":
            name = input("商品名")
            if name not in cart.keys():
                print("不存在")
                continue
            else:
                price = float(input("价格"))
                num = int(input("数量"))
                cart[name]={price:num}
                print("修改成功")
        case "3":
            name = input("商品名")
            if name not in cart.keys():
                print("不存在")
                continue
            else:
                del cart[name]
                print("成功删除")
                continue
        case "4":
            for k in cart.keys():
                a= cart[k]
                for i in a:
                    print(f"商品{k}价格{i} 数量{a[i]}")
            continue
        case "5":
            print("bye")
            break
        case _:
            print("请重新选择")
            continue






