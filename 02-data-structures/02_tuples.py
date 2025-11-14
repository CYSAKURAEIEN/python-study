"""
Python 数据结构：元组 (Tuple)
元组是不可变的序列，一旦创建就不能修改
"""

# ==================== 元组创建 ====================
print("===== 元组创建 =====")

# 使用圆括号
empty_tuple = ()
single_item = (1,)  # 单元素元组需要逗号
numbers = (1, 2, 3, 4, 5)
mixed = (1, "hello", 3.14, True)

print(f"空元组: {empty_tuple}")
print(f"单元素元组: {single_item}")
print(f"数字元组: {numbers}")
print(f"混合元组: {mixed}")

# 不使用括号（元组打包）
fruits = "苹果", "香蕉", "橙子"
print(f"无括号元组: {fruits}, 类型: {type(fruits)}")

# 使用 tuple() 构造函数
from_list = tuple([1, 2, 3])
from_string = tuple("hello")
print(f"从列表创建: {from_list}")
print(f"从字符串创建: {from_string}")

# ==================== 元组访问 ====================
print("\n===== 元组访问 =====")

fruits = ("苹果", "香蕉", "橙子", "葡萄", "西瓜")

# 通过索引访问
print(f"第一个元素: {fruits[0]}")
print(f"最后一个元素: {fruits[-1]}")

# ==================== 元组切片 ====================
print("\n===== 元组切片 =====")

numbers = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9)

print(f"numbers[2:5]: {numbers[2:5]}")
print(f"numbers[:4]: {numbers[:4]}")
print(f"numbers[6:]: {numbers[6:]}")
print(f"numbers[::2]: {numbers[::2]}")
print(f"numbers[::-1]: {numbers[::-1]}")

# ==================== 元组不可变性 ====================
print("\n===== 元组不可变性 =====")

point = (10, 20)
print(f"原元组: {point}")

# 不能修改元素（会报错）
# point[0] = 30  # TypeError

# 但是可以创建新元组
new_point = (30, 40)
print(f"新元组: {new_point}")

# 包含可变对象的元组
tuple_with_list = (1, 2, [3, 4])
print(f"包含列表的元组: {tuple_with_list}")
tuple_with_list[2][0] = 30  # 可以修改列表内容
print(f"修改列表后: {tuple_with_list}")

# ==================== 元组方法 ====================
print("\n===== 元组方法 =====")

numbers = (1, 2, 3, 2, 4, 2, 5)

# count() - 统计元素出现次数
print(f"2 出现的次数: {numbers.count(2)}")

# index() - 查找元素首次出现的索引
print(f"2 的索引: {numbers.index(2)}")

# ==================== 元组操作 ====================
print("\n===== 元组操作 =====")

tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)

# 拼接
combined = tuple1 + tuple2
print(f"拼接: {combined}")

# 重复
repeated = tuple1 * 3
print(f"重复: {repeated}")

# 成员检测
print(f"2 in tuple1: {2 in tuple1}")

# 长度
print(f"tuple1 长度: {len(tuple1)}")

# 最大值、最小值、总和
numbers = (3, 1, 4, 1, 5, 9, 2, 6)
print(f"最大值: {max(numbers)}")
print(f"最小值: {min(numbers)}")
print(f"总和: {sum(numbers)}")

# ==================== 元组解包 ====================
print("\n===== 元组解包 =====")

# 基本解包
point = (10, 20)
x, y = point
print(f"x = {x}, y = {y}")

# 多个值
person = ("张三", 25, "北京")
name, age, city = person
print(f"姓名: {name}, 年龄: {age}, 城市: {city}")

# 使用 * 收集剩余元素
numbers = (1, 2, 3, 4, 5)
first, *rest, last = numbers
print(f"first: {first}, rest: {rest}, last: {last}")

# 交换变量
a, b = 10, 20
print(f"交换前: a={a}, b={b}")
a, b = b, a
print(f"交换后: a={a}, b={b}")

# ==================== 元组与列表的对比 ====================
print("\n===== 元组与列表的对比 =====")

import sys

my_list = [1, 2, 3, 4, 5]
my_tuple = (1, 2, 3, 4, 5)

print(f"列表大小: {sys.getsizeof(my_list)} 字节")
print(f"元组大小: {sys.getsizeof(my_tuple)} 字节")

# 元组的优势：
# 1. 不可变，更安全
# 2. 占用内存更小
# 3. 可以作为字典的键
# 4. 性能略好

# ==================== 元组作为字典键 ====================
print("\n===== 元组作为字典键 =====")

# 元组可以作为字典键（列表不行）
locations = {
    (0, 0): "原点",
    (1, 0): "东",
    (0, 1): "北",
    (-1, 0): "西",
    (0, -1): "南"
}

print(f"(0, 0) 位置: {locations[(0, 0)]}")
print(f"(1, 0) 位置: {locations[(1, 0)]}")

# ==================== 命名元组 ====================
print("\n===== 命名元组 =====")

from collections import namedtuple

# 定义命名元组
Point = namedtuple("Point", ["x", "y"])
Person = namedtuple("Person", ["name", "age", "city"])

# 创建实例
p = Point(10, 20)
person = Person("张三", 25, "北京")

# 访问元素
print(f"点: ({p.x}, {p.y})")
print(f"通过索引: ({p[0]}, {p[1]})")

print(f"姓名: {person.name}")
print(f"年龄: {person.age}")
print(f"城市: {person.city}")

# 转换为字典
print(f"转为字典: {person._asdict()}")

# ==================== 遍历元组 ====================
print("\n===== 遍历元组 =====")

fruits = ("苹果", "香蕉", "橙子", "葡萄")

# 遍历元素
for fruit in fruits:
    print(fruit, end=" ")
print()

# 遍历索引和元素
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# ==================== 实战示例：函数返回多个值 ====================
print("\n===== 实战示例：函数返回多个值 =====")


def get_statistics(numbers):
    """返回列表的统计信息"""
    return min(numbers), max(numbers), sum(numbers) / len(numbers)


data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
minimum, maximum, average = get_statistics(data)
print(f"最小值: {minimum}")
print(f"最大值: {maximum}")
print(f"平均值: {average}")

# ==================== 实战示例：坐标系统 ====================
print("\n===== 实战示例：坐标系统 =====")


def distance(point1, point2):
    """计算两点之间的距离"""
    x1, y1 = point1
    x2, y2 = point2
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5


p1 = (0, 0)
p2 = (3, 4)
dist = distance(p1, p2)
print(f"点 {p1} 到点 {p2} 的距离: {dist}")

# ==================== 实战示例：日期时间 ====================
print("\n===== 实战示例：日期时间 =====")

# 元组常用于表示固定的数据结构
dates = [
    (2024, 1, 1),
    (2024, 6, 1),
    (2024, 12, 25)
]

for year, month, day in dates:
    print(f"{year}年{month}月{day}日")

# ==================== 实战示例：RGB 颜色 ====================
print("\n===== 实战示例：RGB 颜色 =====")

# 颜色定义
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)


def blend_colors(color1, color2):
    """混合两个颜色"""
    r1, g1, b1 = color1
    r2, g2, b2 = color2
    return ((r1 + r2) // 2, (g1 + g2) // 2, (b1 + b2) // 2)


mixed = blend_colors(RED, BLUE)
print(f"红色和蓝色混合: {mixed}")
