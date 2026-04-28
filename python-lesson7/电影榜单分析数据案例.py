import matplotlib.pyplot as ma
import pandas as pd
from mpl_toolkits.axes_grid1.mpl_axes import Axes


def analyze_movie_data():
    """电影榜单数据分析"""
    # 中文显示设置
    ma.rcParams['font.sans-serif'] = ['SimHei']
    
    # 分成4个子图
    fig, ax = ma.subplots(nrows=2, ncols=2, figsize=(20, 10), dpi=100)
    
    # 大标题
    fig.suptitle("电影数据前300", fontsize=10)
    
    # 分成4个子图对象
    ax1: Axes = ax[0, 0]
    ax2: Axes = ax[0, 1]
    ax3: Axes = ax[1, 0]
    ax4: Axes = ax[1, 1]
    
    # 导入数据
    data = pd.read_csv("date/movies.csv", 
                       usecols=["电影名", "年份", "上映时间", "类型", "时长", "评分", "语言"],
                       dtype={"年份": "Int64"})
    data["年份"] = data["年份"].fillna(data["上映时间"].str[0:4])
    
    # 模块一：折线图 - 每年电影数量
    year = data.groupby("年份")["年份"].count()
    year_min = year.index.min()
    year_max = year.index.max()
    x = [i for i in range(year_min, year_max + 1)]
    y = [int(year.get(i, 0)) for i in x]
    
    ax1.plot(x, y)
    ax1.set_title("每年电影数量")
    ax1.set_xlabel("年份")
    ax1.set_ylabel("数量")
    ax1.set_xticks(x[::10])
    
    # 模块二：柱状图 - 电影语言数量
    zhu = data.groupby("语言")["语言"].count().sort_values(ascending=False)
    x_l = zhu.index.tolist()
    y_l = zhu.values.tolist()
    
    ax2.bar(x_l, y_l)
    ax2.set_title("电影语言数量")
    ax2.set_xlabel("语言")
    ax2.set_ylabel("数量")
    ax2.tick_params(axis="x", rotation=45)
    
    # 模块三：柱状图 - 不同类型电影数量
    count_dic = {}
    for types in data["类型"].str.split(","):
        for type_item in types:
            if type_item in count_dic:
                count_dic[type_item] += 1
            else:
                count_dic[type_item] = 1
    
    x_c_d = count_dic.keys()
    y_c_d = count_dic.values()
    
    ax3.bar(x_c_d, y_c_d)
    ax3.set_title("电影类型数量")
    ax3.set_xlabel("类型")
    ax3.set_ylabel("数量")
    ax3.tick_params(axis="x", rotation=45)
    
    # 模块四：饼状图 - 电影评分占比
    count_pie = data.groupby("评分")["评分"].count()
    zong = count_pie.sum()
    big = count_pie.loc[count_pie >= zong * 0.08]
    small = count_pie.loc[count_pie < zong * 0.08]
    
    if len(small) > 0:
        big["其他"] = small.sum()
    
    ind = big.index.tolist()
    ind_value = big.values.tolist()
    
    ax4.pie(ind_value, labels=ind, autopct="%1.1f%%")
    ax4.set_title("电影评分占比", fontsize=10)
    ax4.legend(loc="lower center", bbox_to_anchor=(0.5, -0.1), ncol=5)
    ma.savefig("date/movie.png")
    
    # 显示图表
    ma.show()


if __name__ == "__main__":
    analyze_movie_data()
