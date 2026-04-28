import csv
from mimetypes import init
import re
import requests
from gitdb.util import join
from lxml import html
#常量定义
CSV_MOVIE_URL= "D:\develop\python-project\PythonProject\python-lesson6\csv_date\movies1.csv"
BASE_URL= "https://www.themoviedb.org"
TOP_URL1= "https://www.themoviedb.org/movie/top-rated"#默认第一页
TOP_URL2= "https://www.themoviedb.org/discover/movie/items"


#获取年份
def mv_year(movie_years):
    result= movie_years[0].strip() if movie_years else ""
    return result.replace("(", "").replace(")", "")

#获取上映时间
def mv_time(movie_dates):
    result= movie_dates[0].strip() if movie_dates else ""
    return re.search(r"\d{4}-\d{2}-\d{2}",result).group()


#获取电影时长
def mv_long_time(movie_cost_times):
    result= movie_cost_times[0].strip() if movie_cost_times else ""
    h= re.search(r"(\d+)h", result)
    m= re.search(r"(\d+)m", result)
    h1= int(h.group(1))if h else 0
    m1= int(m.group(1))if m else 0
    return h1*60+m1
#获取电影信息
def get_mv_info(mv_info_url):
    response= requests.get(mv_info_url,timeout=60)
    movie_doc= html.fromstring(response.text)
    print(f"正在获取{mv_info_url}")
    #获取电影信息
    movie_names = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/h2/a/text()")  # 电影名称
    movie_years = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/h2/span/text()")  # 上映年份
    movie_dates = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/div/span[@class='release']/text()")  # 上映时间
    movie_tags = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/div/span[@class='genres']/a/text()")  # 类型
    movie_cost_times = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/div/span[@class='runtime']/text()")  # 时长
    movie_scores = movie_doc.xpath("//*[@id='consensus_pill']/div/div[1]/div/div/@data-percent")  # 评分
    movie_languages = movie_doc.xpath(  "//*[@id='media_v4']/div/div/div[2]/div/section/div[1]/div/section[1]/p[3]/text()")  # 语言
    movie_directors = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[3]/ol/li[1]/p[1]/a/text()")  # 导演
    movie_authors = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[3]/ol/li[2]/p[1]/a/text()")  # 作者
    movie_slogans = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[3]/h3[1]/text()")  # 宣传语
    movie_descriptions = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[3]/div/p/text()")  # 简介
    #将数据封装成字典
    mv_dic= {
        "电影名称": movie_names[0].strip() if movie_names else "",
        "上映年份": mv_year(movie_years),
        "上映时间": mv_time(movie_dates),
        "类型": ", ".join(movie_tags) if movie_tags else "",
        "时长": mv_long_time(movie_cost_times),
        "评分": movie_scores[0].strip() if movie_scores else "",
        "语言": movie_languages[0].strip() if movie_languages else "",
        "导演": ", ".join(movie_directors) if movie_directors else "",
        "作者": ", ".join(movie_authors) if movie_authors else "",
        "宣传语": movie_slogans[0].strip() if movie_slogans else "",
        "简介": movie_descriptions[0].strip() if movie_descriptions else ""
    }

    return mv_dic
#保存为CSV文件
def save_csv(all_movies):
    with open(CSV_MOVIE_URL,"w",encoding="utf-8",newline="") as csvfile:
        file= csv.DictWriter(csvfile,fieldnames=all_movies[0].keys())
        file.writeheader()
        file.writerows(all_movies)

#主函数
def main():
    #循环获取所有页面的
    all_movies = []
    for page in range(1,6):
    #1.获取网页数据
        if page == 1:
            all_date= requests.get(TOP_URL1,timeout=60)
        else:
            all_date= requests.post(TOP_URL2,f"air_date.gte=&air_date.lte=&certification=&certification_country=CN&debug=&first_air_date.gte=&first_air_date.lte=&include_adult=false&include_softcore=false&latest_ceremony.gte=&latest_ceremony.lte=&page={page}&primary_release_date.gte=&primary_release_date.lte=&region=&release_date.gte=&release_date.lte=2026-10-22&show_me=everything&sort_by=vote_average.desc&vote_average.gte=0&vote_average.lte=10&vote_count.gte=300&watch_region=CN&with_genres=&with_keywords=&with_networks=&with_origin_country=&with_original_language=&with_watch_monetization_types=&with_watch_providers=&with_release_type=&with_runtime.gte=0&with_runtime.lte=400",timeout=60)
        st_date= html.fromstring(all_date.text)
        #2.要所有电影的信息
        mv_list = st_date.xpath("//div[contains(@class, 'poster-card')]")
    #3.要每个电影的信息
        print(f"正在获取第{page}页电影信息")

        for mv in mv_list:
            mv_url= mv.xpath("./div/div/a/@href")
            if mv_url:
                mv_info_url= BASE_URL+mv_url[0]
                mv_info= get_mv_info(mv_info_url)
                all_movies.append(mv_info)
#4.保存为CSV文件
    print("保存为csv数据")
    save_csv(all_movies)







if __name__ == "__main__":
    main()