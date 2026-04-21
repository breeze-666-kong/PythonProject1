def jisuanqi(*args,juan= 0,jifen= 0,yunfei= 0.0):
    shang= [goods[1]*goods[2] for goods in args]
    total= sum(shang)
    #优惠卷
    if total>=5000 and juan<total:
        total-=juan
    else:
        print("无法使用优惠卷")
    #积分
    if total>=5000 and jifen//100<total:
        total=total-jifen//100
    else:
        print("无法使用积分")
    total+=yunfei
    return total
print(jisuanqi(("苹果",4888,2),("地瓜",222,2),jifen= 200,yunfei=2))