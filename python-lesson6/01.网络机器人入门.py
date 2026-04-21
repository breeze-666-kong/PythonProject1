import requests
# 获取网页数据
target_url = "https://www.tiobe.com/tiobe-index/"
# 发送请求
response = requests.get(target_url)
#输出数据
print(response.text)