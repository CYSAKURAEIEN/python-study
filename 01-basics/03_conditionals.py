"""
Python 基础：条件语句
"""

# ==================== if 语句 ====================
print("===== if 语句 =====")

age = 18

if age >= 18:
    print("你已经成年了")

# ==================== if-else 语句 ====================
print("\n===== if-else 语句 =====")

temperature = 25

if temperature > 30:
    print("天气很热")
else:
    print("天气不算太热")

# ==================== if-elif-else 语句 ====================
print("\n===== if-elif-else 语句 =====")

score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"分数: {score}, 等级: {grade}")

# ==================== 嵌套 if 语句 ====================
print("\n===== 嵌套 if 语句 =====")

username = "admin"
password = "123456"

if username == "admin":
    if password == "123456":
        print("登录成功")
    else:
        print("密码错误")
else:
    print("用户名不存在")

# ==================== 多条件判断 ====================
print("\n===== 多条件判断 =====")

age = 25
has_license = True

if age >= 18 and has_license:
    print("可以开车")
else:
    print("不能开车")

# ==================== 三元运算符 ====================
print("\n===== 三元运算符 =====")

x = 10
result = "正数" if x > 0 else "非正数"
print(f"{x} 是 {result}")

# 更复杂的三元运算符
y = 0
result = "正数" if y > 0 else ("负数" if y < 0 else "零")
print(f"{y} 是 {result}")

# ==================== pass 语句 ====================
print("\n===== pass 语句 =====")

# pass 是空语句，用于占位
is_weekend = False

if is_weekend:
    pass  # TODO: 添加周末的逻辑
else:
    print("今天是工作日")

# ==================== 实战示例：判断闰年 ====================
print("\n===== 实战示例：判断闰年 =====")

year = 2024

# 闰年判断规则：
# 1. 能被 4 整除但不能被 100 整除
# 2. 或者能被 400 整除
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} 是闰年")
else:
    print(f"{year} 不是闰年")

# ==================== 实战示例：成绩评定系统 ====================
print("\n===== 实战示例：成绩评定系统 =====")

chinese = 85
math = 92
english = 78

average = (chinese + math + english) / 3

print(f"语文: {chinese}, 数学: {math}, 英语: {english}")
print(f"平均分: {average:.2f}")

if average >= 90:
    print("评价: 优秀")
elif average >= 80:
    print("评价: 良好")
elif average >= 70:
    print("评价: 中等")
elif average >= 60:
    print("评价: 及格")
else:
    print("评价: 不及格")

# ==================== 实战示例：简单计算器 ====================
print("\n===== 实战示例：简单计算器 =====")

num1 = 10
num2 = 5
operator = "+"

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        result = "错误：除数不能为零"
else:
    result = "错误：未知的运算符"

print(f"{num1} {operator} {num2} = {result}")

# ==================== match-case 语句（Python 3.10+）====================
print("\n===== match-case 语句（Python 3.10+）=====")

# 类似于其他语言的 switch-case
status_code = 200

match status_code:
    case 200:
        print("请求成功")
    case 404:
        print("页面未找到")
    case 500:
        print("服务器错误")
    case _:  # 默认情况
        print("未知状态码")
