#不定长参数 根据传入的数据计算最大值最小值平均值
def jisuan (*args,**kwargs):
    """
    计算最大值最小值平均值
    :param args: 不定长位置参数
    :param kwargs: 不定长关键词参数
    :return: 最大值,最小值,平均值
    """
    a= max(args)
    b= min(args)
    c= sum(args)/len(args)
    return a,b,round(c,1)
a,b,c= jisuan(1,2,3,4,5,6,7,8,9,round1=3,print1= True )
print(f"最大值{a},最小值{b},平均值{c}")