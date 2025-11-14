"""
Python 基础：模块和导入
"""

# ==================== 导入标准库模块 ====================
print("===== 导入标准库模块 =====")

# 导入整个模块
import math

print(f"圆周率: {math.pi}")
print(f"平方根 16: {math.sqrt(16)}")
print(f"向上取整 3.2: {math.ceil(3.2)}")
print(f"向下取整 3.8: {math.floor(3.8)}")

# ==================== 导入特定函数 ====================
print("\n===== 导入特定函数 =====")

from math import sin, cos, tan, radians

angle = 45
angle_rad = radians(angle)
print(f"{angle}° 的正弦值: {sin(angle_rad):.4f}")
print(f"{angle}° 的余弦值: {cos(angle_rad):.4f}")
print(f"{angle}° 的正切值: {tan(angle_rad):.4f}")

# ==================== 使用别名 ====================
print("\n===== 使用别名 =====")

import math as m
import random as rd

print(f"e 的值: {m.e}")
print(f"随机数: {rd.randint(1, 10)}")

# ==================== random 模块 ====================
print("\n===== random 模块 =====")

import random

# 生成随机整数
print(f"1-100 之间的随机整数: {random.randint(1, 100)}")

# 生成随机浮点数
print(f"0-1 之间的随机浮点数: {random.random()}")

# 从列表中随机选择
colors = ["红", "绿", "蓝", "黄"]
print(f"随机颜色: {random.choice(colors)}")

# 打乱列表顺序
numbers = [1, 2, 3, 4, 5]
random.shuffle(numbers)
print(f"打乱后的列表: {numbers}")

# ==================== datetime 模块 ====================
print("\n===== datetime 模块 =====")

from datetime import datetime, date, time, timedelta

# 当前日期时间
now = datetime.now()
print(f"当前时间: {now}")
print(f"年份: {now.year}")
print(f"月份: {now.month}")
print(f"日期: {now.day}")
print(f"小时: {now.hour}")
print(f"分钟: {now.minute}")

# 格式化日期时间
print(f"格式化时间: {now.strftime('%Y-%m-%d %H:%M:%S')}")

# 日期计算
today = date.today()
tomorrow = today + timedelta(days=1)
print(f"今天: {today}")
print(f"明天: {tomorrow}")

# ==================== os 模块 ====================
print("\n===== os 模块 =====")

import os

# 当前工作目录
print(f"当前目录: {os.getcwd()}")

# 列出目录内容（示例）
# print(f"目录内容: {os.listdir('.')}")

# 路径操作
file_path = "/home/user/file.txt"
print(f"目录名: {os.path.dirname(file_path)}")
print(f"文件名: {os.path.basename(file_path)}")
print(f"路径拼接: {os.path.join('dir', 'subdir', 'file.txt')}")

# ==================== sys 模块 ====================
print("\n===== sys 模块 =====")

import sys

print(f"Python 版本: {sys.version}")
print(f"平台: {sys.platform}")
# print(f"命令行参数: {sys.argv}")

# ==================== collections 模块 ====================
print("\n===== collections 模块 =====")

from collections import Counter, defaultdict, namedtuple

# Counter：计数器
words = ["apple", "banana", "apple", "orange", "banana", "apple"]
word_count = Counter(words)
print(f"单词计数: {word_count}")
print(f"最常见的 2 个: {word_count.most_common(2)}")

# defaultdict：带默认值的字典
dd = defaultdict(int)  # 默认值为 0
dd["a"] += 1
dd["b"] += 2
print(f"defaultdict: {dict(dd)}")

# namedtuple：命名元组
Point = namedtuple("Point", ["x", "y"])
p = Point(3, 4)
print(f"点的坐标: x={p.x}, y={p.y}")

# ==================== itertools 模块 ====================
print("\n===== itertools 模块 =====")

from itertools import count, cycle, repeat, combinations, permutations

# count：无限计数器
counter = count(start=1, step=2)
print(f"前 5 个奇数: {[next(counter) for _ in range(5)]}")

# cycle：循环迭代器
cycler = cycle([1, 2, 3])
print(f"循环 7 次: {[next(cycler) for _ in range(7)]}")

# repeat：重复元素
repeater = repeat("Hello", 3)
print(f"重复 3 次: {list(repeater)}")

# combinations：组合
items = [1, 2, 3]
print(f"2 个元素的组合: {list(combinations(items, 2))}")

# permutations：排列
print(f"2 个元素的排列: {list(permutations(items, 2))}")

# ==================== re 模块（正则表达式）====================
print("\n===== re 模块（正则表达式）=====")

import re

text = "我的手机号是 13812345678，邮箱是 user@example.com"

# 查找手机号
phone_pattern = r"\d{11}"
phone = re.search(phone_pattern, text)
if phone:
    print(f"找到手机号: {phone.group()}")

# 查找邮箱
email_pattern = r"\w+@\w+\.\w+"
email = re.search(email_pattern, text)
if email:
    print(f"找到邮箱: {email.group()}")

# 查找所有数字
numbers_text = "我有 3 个苹果，5 个香蕉，2 个橙子"
numbers = re.findall(r"\d+", numbers_text)
print(f"所有数字: {numbers}")

# 替换
new_text = re.sub(r"\d+", "X", numbers_text)
print(f"替换后: {new_text}")

# ==================== json 模块 ====================
print("\n===== json 模块 =====")

import json

# Python 对象转 JSON
person = {
    "name": "张三",
    "age": 25,
    "city": "北京",
    "hobbies": ["reading", "coding"]
}

json_str = json.dumps(person, ensure_ascii=False, indent=2)
print(f"转为 JSON:\n{json_str}")

# JSON 转 Python 对象
json_data = '{"name": "李四", "age": 30}'
person_obj = json.loads(json_data)
print(f"解析 JSON: {person_obj}")

# ==================== 自定义模块（示例）====================
print("\n===== 自定义模块（示例）=====")

# 在实际项目中，你可以创建自己的模块
# 例如：创建 mymodule.py 文件，然后使用 import mymodule

# mymodule.py 内容示例：
"""
def my_function():
    return "Hello from my module!"

MY_CONSTANT = 42
"""

# 导入自定义模块：
# import mymodule
# print(mymodule.my_function())
# print(mymodule.MY_CONSTANT)

print("提示：创建 .py 文件即可作为模块导入")

# ==================== __name__ == "__main__" ====================
print("\n===== __name__ == '__main__' =====")

print(f"当前模块名: {__name__}")

# 这个判断用于确定模块是直接运行还是被导入
if __name__ == "__main__":
    print("这个文件是直接运行的")
else:
    print("这个文件是被导入的")
