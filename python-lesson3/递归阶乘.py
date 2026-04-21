#阶乘
def jc(n):
    if n==1:
        return 1
    else:
        return n*jc(n-1)
a= int(input("输入数据"))
print(jc(a))
