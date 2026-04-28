import csv
#方式一原始写入
# with open("csv_date/csv01.csv","w",encoding="utf-8") as f:
#     f.write("姓名,年龄,性别\n")
#     f.write("张三,18,男\n")
#     f.write("王五,19,女\n")
#     f.write("赵六,20,男\n")
# with open("csv_date/csv01.csv","r",encoding="utf-8") as f:
#     file=f.read()
#     print(file)
#方式二csv模块写入
# with open("csv_date/csv02.csv","w",encoding="utf-8",newline="") as f:
#     wirte= csv.DictWriter(f,["姓名","年龄","性别"])
#     wirte.writeheader()
#     wirte.writerow({"姓名":"张三","年龄":"18","性别":"男"})
#     wirte.writerow({"姓名":"王五","年龄":"19","性别":"女"})
#     wirte.writerow({"姓名":"赵六","年龄":"20","性别":"男"})
with open("csv_date/csv02.csv","r",encoding="utf-8") as f:
    file=csv.DictReader(f)
    for i in file:
        print(i)



