import requests
from lxml import html
# 获取网页数据
target_url = "https://www.tiobe.com/tiobe-index/"
# 发送请求
response = requests.get(target_url)
#输出数据
#print(response.text)
doc= html.fromstring(response.text)
doc1= doc.xpath("//*[@id='top20']/thead/tr/th[1]")
print(doc1)
tr_list= doc.xpath("//*[@id='top20']/tbody/tr")
for tr in tr_list:
    name= tr.xpath("./td/text()")
    print(name)