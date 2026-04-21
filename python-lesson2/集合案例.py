# 选修足球学生名单
football_set = {"王林", "曾牛", "徐立国", "遁天", "天运子", "韩立", "厉飞雨", "乌丑", "紫灵"}

# 选修篮球学生名单
basketball_set = {"张铁", "墨居仁","王林", "姜老道", "曾牛", "王蝉", "韩立", "天运子", "李化元", "厉飞雨", "云露"}

# 选修法语学生名单
french_set = {"许木", "王卓", "十三", "虎咆", "姜老道", "天运子",  "红蝶", "厉飞雨", "韩立", "曾牛"}

# 选修艺术学生名单
art_set = { "遁天", "天运子", "韩立", "虎咆", "姜老道", "紫灵"}
a = art_set.intersection(basketball_set)
print(a)
#第二种
b= art_set&basketball_set
print(b)
#全修的
c= french_set&football_set
d= c&b
print(d)

basball= basketball_set.difference(football_set)
print(basball)
basball1= basketball_set-football_set
print(basball1)
basball3= {s for s in basketball_set if s not  in football_set}
print(basball3)
 
# 每个学生选修了多少节课
all_set= basketball_set | football_set | art_set | french_set

all_list= [*football_set,*basketball_set,*art_set,*french_set]

for s in all_set:
    print(f"{s}选修了{all_list.count(s)}")




