# dict1 = {"王林": 670, "李慕婉": 608, "徐立国": 580, "张立": 68}
#
# dict2={"我":100,"你":200,"他":300}
# print(dict2["我"])
# dict2["我"]= 400
# print(dict2)


dict1 = {"王林": 670, "李慕婉": 608, "徐立国": 580, "张立": 68}
dict1["唐三"]=444
print(dict1)
dict1["唐三"]= 111
print(dict1)
a= dict1.pop("唐三")
print(a)
print(dict1)
del dict1["王林"]
print(dict1)
print(dict1.keys())
print(dict1.values())
print(dict1.items())
print(dict1["李慕婉"])
print(dict1.get("李慕婉"))
for k in dict1.keys():
    print(f"{k}:{dict1[k]}")
for a,b in dict1.items():
    print(f"{a}:{b}")



