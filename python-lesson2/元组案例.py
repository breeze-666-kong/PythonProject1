students = (
    ("S001", "王林", 85, 92, 78),
    ("S002", "李慕婉", 92, 88, 95),
    ("S003", "十三", 78, 85, 82),
    ("S004", "曾牛", 88, 79, 91),
    ("S005", "周轶", 95, 96, 89),
    ("S006", "王卓", 76, 82, 77),
    ("S007", "红蝶", 89, 91, 94),
    ("S008", "徐立国", 75, 69, 82),
    ("S009", "许木", 86, 89, 98),
    ("S010", "遁天", 66, 59, 72)
)
for stu in students:
    sum1=int(stu[2])+int(stu[3])+int(stu[4])
    arg=sum1/3
    print(f"{stu[0]}姓名{stu[1]}的总分为{sum1},平均分为{arg:.1f}")

chinese= [sore[2] for sore in students ]
math= [sore[3] for sore in students ]
english= [sore[4] for sore in students ]

print(f"最高分{max(chinese)},最低{min(chinese)},平均分{sum(chinese)/ len(chinese):.1f}")
print(f"最高分{max(math)},最低{min(math)},平均分{sum(math)/ len(math):.1f}")
print(f"最高分{max(english)},最低{min(english)},平均分{sum(english)/ len(english):.1f}")

for youxiu in students:
    arg2= (youxiu[2]+youxiu[3]+youxiu[4])/3
    if arg2>=90:
        print(f"优秀是 {youxiu[1]}")
