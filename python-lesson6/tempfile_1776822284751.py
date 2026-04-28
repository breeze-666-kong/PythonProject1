import csv

import requests
from lxml import html

#常量定义
BASE_URL= "https://www.themoviedb.org"
TOP_URL= "https://www.themoviedb.org/movie/top-rated"

#主函数
def main():
    # 1.获取网页数据
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    
    all_date = requests.get(TOP_URL, headers=headers, timeout=60)
    
    # 检查请求状态
    print(f"请求状态码: {all_date.status_code}")
    print(f"响应长度: {len(all_date.text)} 字符")
    
    if all_date.status_code != 200:
        print("请求失败！")
        return
    
    st_date = html.fromstring(all_date.text)
    
    # 2.要所有电影的信息 - 使用更通用的XPath
    # 先尝试多种可能的选择器
    mv_list = st_date.xpath("//div[contains(@class, 'poster-card')]")
    
    if not mv_list:
        mv_list = st_date.xpath("//a[contains(@href, '/movie/')]/..")
    
    if not mv_list:
        mv_list = st_date.xpath("//div[@class='card']")
    
    print(f"找到 {len(mv_list)} 个电影卡片")
    
    # 如果还是没找到，保存HTML以便调试
    if not mv_list:
        with open('debug_page.html', 'w', encoding='utf-8') as f:
            f.write(all_date.text)
        print("未找到电影卡片，已保存HTML到 debug_page.html")
        print("请在浏览器中打开该文件，右键检查元素查看正确的类名")
        return
    
    # 3.要每个电影的信息
    all_movies = []
    for i, mv in enumerate(mv_list[:5]):  # 先测试前5个
        print(f"\n--- 电影 {i+1} ---")
        
        # 提取链接
        mv_url = mv.xpath(".//a[contains(@href, '/movie/')]/@href")
        if mv_url:
            mv_info_url = BASE_URL + mv_url[0]
            print(f"URL: {mv_info_url}")
            
            # 提取标题
            title = mv.xpath(".//h2/text() | .//p[@class='title']/text() | .//span[contains(@class, 'title')]/text()")
            if title:
                print(f"标题: {title[0].strip()}")
            
            # 提取评分
            rating = mv.xpath(".//span[contains(@class, 'rating')]/text() | .//div[contains(@class, 'vote')]/text()")
            if rating:
                print(f"评分: {rating[0].strip()}")
            
            all_movies.append({
                'url': mv_info_url,
                'title': title[0].strip() if title else '',
                'rating': rating[0].strip() if rating else ''
            })
    
    print(f"\n总共收集了 {len(all_movies)} 部电影的信息")


#4.保存为CSV文件





if __name__ == "__main__":
    main()
