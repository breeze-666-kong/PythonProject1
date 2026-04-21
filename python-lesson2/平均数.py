nmu_list= []
for i in range(5):
    num= int(input("输入数据"))
    nmu_list.append(num)
print(nmu_list)
nmu_list.sort()
print(nmu_list)
print(nmu_list[0])
print(nmu_list[-1])
print("平均值",sum(nmu_list)/len(nmu_list))