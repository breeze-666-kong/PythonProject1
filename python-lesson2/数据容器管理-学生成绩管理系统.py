stud={}
menu = """
############ 购物车系统 ############
#          1. 添加学生信息          #
#          2. 修改学生信息          #
#          3. 删除学生信息          #
#          4. 查询学生信息          #
#          5. 查询所有信息          #
#          6. 统计成员成绩          #
#          7. 退出系统             #
##################################
"""
print(menu)

while True:
    num = input("请选择")
    match num:
        case "1":
            name= input("学生姓名")
            if(name  in stud):
                print("已存在")
                continue
            else:
                chinese= float(input("语文成绩"))
                math= float(input("数学成绩"))
                english= float(input("英语成绩"))
                stud[name]=[chinese,math,english]
            print("成功添加")
            continue
        case "2":
            name= input("修改学生名字")
            if name not in stud:
                print("不存在")
                continue
            else:
                chinese = float(input("语文成绩"))
                math = float(input("数学成绩"))
                english = float(input("英语成绩"))
                stud[name]= [chinese,math,english]
                print("成功修改")
                continue
        case "3":
            name= input("学生姓名")
            if name not in stud:
                print("不存在")
                continue
            else:
                del stud[name]
                print("成功删除")
                continue
        case "4":
            name= input("要查询的学生姓名")
            if name not in stud:
                print("不存在")
                continue
            else:
                list= stud[name]
                print(f"{name}的语文{list[0]},数学{list[1]},英语{list[2]}")
                continue
        case "5":
            for name in stud.keys():
                list= stud[name]
                print(f"{name}的语文{list[0]},数学{list[1]},英语{list[2]}")
                continue
        case "6":
            sum1= 0
            sum2= 0
            sum3= 0
            chinese= []
            math= []
            english= []
            chinese_num1= 0
            chinese_num2= 0
            for name in stud.keys():
                list= stud[name]
                chinese.append(list[0])
                math.append(list[1])
                english.append(list[2])
                sum1 += list[0]
                sum2 += list[1]
                sum3 += list[2]
            print(f"语文平均分是{sum1/ len(stud):.1f},数学平均分是{sum2/len(stud):.1f},英语的平均分是{sum3/len(stud):.1f}")
            print(f"语文最高分是{max(chinese)},最低分{min(chinese)},数学最高分是{max(math)},最低分{min(math)},英语最高分是{max(english)},最低分{min(english)}")
            max_c_name= [ name for name,score in stud.items() if score[0] ==max(chinese)]
            min_c_name= [ name for name,score in stud.items() if score[0] ==min(chinese)]
            max_m_name= [ name for name,score in stud.items() if score[1] ==min(math)]
            min_m_name= [ name for name,score in stud.items() if score[1] ==min(math)]
            max_e_name= [ name for name,score in stud.items() if score[2] ==min(english)]
            min_e_name= [ name for name,score in stud.items() if score[2] ==min(english)]
            print(f"语文最高分的人是{max_c_name},最低分的人是{min_c_name},数学最高分的人是{max_m_name},最低分的人是{min_m_name},英语最高分的人是{max_e_name},最低分的人是{min_e_name}")
        case "7":
            print("bye")
            break
        case _:
            print("请重新输入")
            continue












