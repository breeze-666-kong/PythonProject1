# mail= input("输入邮箱")
# if mail.count("@")== 1 and "." in mail:
#     print(f"{mail} 对")
# else:
#     print(f"{mail} 错")

s = input("请输入一个字符串：")

# 反转字符串（最基础的写法）
reverse_s = ""
for char in s:
    reverse_s = char + reverse_s
    print(reverse_s)
if s== reverse_s:
    print("是")
else:
    print("否")
a= "111"
a= a+"111"
print(a)

