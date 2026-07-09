# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。


# 存储全部学生，列表嵌套字典
student_list = []

def add_student():
    """录入学生信息与各科成绩"""
    name = input("请输入学生姓名：")
    sid = input("请输入学生学号：")
    chinese = float(input("语文成绩："))
    math = float(input("数学成绩："))
    english = float(input("英语成绩："))
    student = {
        "name": name,
        "sid": sid,
        "scores": [chinese, math, english]
    }
    student_list.append(student)
    print("✅ 学生信息录入完成！")

def query_student():
    """按姓名查询学生信息与成绩"""
    search_name = input("输入要查询的学生姓名：")
    find_flag = False
    for stu in student_list:
        if stu["name"] == search_name:
            find_flag = True
            print("=====学生信息=====")
            print(f"姓名：{stu['name']}  学号：{stu['sid']}")
            print(f"语文：{stu['scores'][0]} 数学：{stu['scores'][1]} 英语：{stu['scores'][2]}")
            total = sum(stu["scores"])
            avg = total / 3
            print(f"总分：{total:.2f} 平均分：{avg:.2f}")
    if not find_flag:
        print("❌ 未找到该学生")

def stat_all():
    """统计全部学生平均分、最高分、最低分"""
    if len(student_list) == 0:
        print("暂无学生数据！")
        return
    all_score = []
    for stu in student_list:
        all_score.extend(stu["scores"])
    max_s = max(all_score)
    min_s = min(all_score)
    avg_s = sum(all_score) / len(all_score)
    print("=====全体成绩统计=====")
    print(f"最高分：{max_s}")
    print(f"最低分：{min_s}")
    print(f"全部科目平均分：{avg_s:.2f}")

def menu():
    """菜单主循环"""
    while True:
        print("\n=====学生成绩管理系统=====")
        print("1.录入学生成绩")
        print("2.查询学生信息")
        print("3.全体成绩统计")
        print("0.退出系统")
        choice = input("请输入功能序号：")
        if choice == "1":
            add_student()
        elif choice == "2":
            query_student()
        elif choice == "3":
            stat_all()
        elif choice == "0":
            print("程序已退出")
            break
        else:
            print("输入错误，请选择0-3")

# 启动程序
if __name__ == "__main__":
    menu()

import math
import time

# 1.加法函数
def add(a, b):
    return a + b

# 2.减法函数
def sub(a, b):
    return a - b

# 3.乘法函数
def mul(a, b):
    return a * b

# 4.除法函数（除零判断）
def div(a, b):
    if b == 0:
        raise ZeroDivisionError("除数不能为0")
    return a / b

# 5.幂运算
def power(a, b):
    return a ** b

# 6.开平方
def sqrt_func(a):
    if a < 0:
        raise ValueError("负数无法开平方")
    return math.sqrt(a)

# 7.保存计算记录到txt文件
def save_record(expr, res):
    with open("calc_history.txt", "a", encoding="utf-8") as f:
        t = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        f.write(f"[{t}] {expr} = {res}\n")

# 8.读取历史记录
def read_history():
    try:
        with open("calc_history.txt", "r", encoding="utf-8") as f:
            content = f.read()
            if content == "":
                print("暂无计算记录")
            else:
                print("=====历史计算记录=====\n" + content)
    except FileNotFoundError:
        print("暂无记录文件，还未进行过计算")

# 计算器主界面
def calc_main():
    while True:
        print("\n=====多功能计算器=====")
        print("1.加法  2.减法  3.乘法  4.除法")
        print("5.幂运算 6.开平方 7.查看历史记录 0.退出")
        op = input("请输入功能编号：")
        if op == "0":
            print("计算器退出")
            break
        if op == "7":
            read_history()
            continue
        # 数值异常捕获
        try:
            num1 = float(input("输入第一个数字："))
            if op != "6":
                num2 = float(input("输入第二个数字："))
            result = 0
            exp_str = ""
            if op == "1":
                result = add(num1, num2)
                exp_str = f"{num1} + {num2}"
            elif op == "2":
                result = sub(num1, num2)
                exp_str = f"{num1} - {num2}"
            elif op == "3":
                result = mul(num1, num2)
                exp_str = f"{num1} × {num2}"
            elif op == "4":
                result = div(num1, num2)
                exp_str = f"{num1} ÷ {num2}"
            elif op == "5":
                result = power(num1, num2)
                exp_str = f"{num1} ^ {num2}"
            elif op == "6":
                result = sqrt_func(num1)
                exp_str = f"√{num1}"
            else:
                print("功能编号错误")
                continue
            print(f"计算结果：{exp_str} = {result:.2f}")
            save_record(exp_str, result)
        except ValueError as e:
            print(f"输入错误：{e}，请输入合法数字")
        except ZeroDivisionError as e:
            print(f"计算错误：{e}")

if __name__ == "__main__":
    calc_main()

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助
