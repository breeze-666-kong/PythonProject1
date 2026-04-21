# def out_line () :
#     print("_________--------------")
# out_line()

def circle_zhou (r):
    """
    这个是计算圆的周长的
    :param r: 半径
    :return: 周长
    """
    return round(2*r*3.14,1)
print(circle_zhou(10))
help(circle_zhou)


def circle_zhou_mian (r):

    return round(2*r*3.14,1),round(r**2*3.14)
zhou,mian= circle_zhou_mian(10)
print(zhou,mian)










