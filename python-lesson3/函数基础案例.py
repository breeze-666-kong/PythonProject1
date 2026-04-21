#三角形的面积
from idlelib import debugger_r


def triangle_area(b,h) :
    """
    三角形面积
    :param b:底
    :param h: 高
    :return: 面积
    """
    return b*h/2
a= float(input("三角形底"))
b= float(input("三角形高"))
print(f"面积是{triangle_area(a,b)}")
#统计元音字母数量
def yuan_count (s) :
    """
    统计元音字母数量
    :param s: 字符串
    :return: 元音字母数量
    """
    sum= 0
    for i in s:
        if i in "aeiouAEIOU" :
             sum+=1
    return sum
str_input=input("输入字符串")
print(yuan_count(str_input))

#计算班级成绩的最高分,最低分,平均分
def tuple_score (score_list) :
    """
    计算班级成绩的最高分,最低分,平均分
    :param score_list: 分数数组
    :return: 最高分,最低分,平均分
    """
    max_score= max(score_list)
    min_score= min(score_list)
    jun = round(sum(score_list)/len(score_list),1)
    return max_score,min_score,jun
score_list=[]
while True:
    s= int(input("输入成绩,输入完成请摁000"))
    if s== 000 :
        break
    else:
        score_list.append(s)
print(tuple_score(score_list))




















