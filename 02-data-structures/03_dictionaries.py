"""
Python 数据结构：字典 (Dictionary)
字典是键值对的无序集合
"""

# ==================== 字典创建 ====================
print("===== 字典创建 =====")

# 使用花括号
empty_dict = {}
person = {"name": "张三", "age": 25, "city": "北京"}
print(f"person: {person}")

# 使用 dict() 构造函数
person2 = dict(name="李四", age=30, city="上海")
print(f"person2: {person2}")

# 从键值对列表创建
pairs = [("a", 1), ("b", 2), ("c", 3)]
dict_from_pairs = dict(pairs)
print(f"从键值对创建: {dict_from_pairs}")

# 使用字典推导式
squares = {x: x**2 for x in range(1, 6)}
print(f"字典推导式: {squares}")

# ==================== 字典访问 ====================
print("\n===== 字典访问 =====")

person = {"name": "张三", "age": 25, "city": "北京"}

# 使用键访问
print(f"姓名: {person['name']}")
print(f"年龄: {person['age']}")

# 使用 get() 方法（推荐）
print(f"城市: {person.get('city')}")
print(f"职业: {person.get('job', '未知')}")  # 不存在时返回默认值

# 直接访问不存在的键会报错
# print(person["job"])  # KeyError

# ==================== 字典修改 ====================
print("\n===== 字典修改 =====")

person = {"name": "张三", "age": 25}
print(f"原字典: {person}")

# 修改值
person["age"] = 26
print(f"修改年龄后: {person}")

# 添加新键值对
person["city"] = "北京"
print(f"添加城市后: {person}")

# update() - 批量更新
person.update({"job": "工程师", "salary": 10000})
print(f"批量更新后: {person}")

# ==================== 字典删除 ====================
print("\n===== 字典删除 =====")

person = {"name": "张三", "age": 25, "city": "北京", "job": "工程师"}

# del - 删除指定键
del person["job"]
print(f"删除 job 后: {person}")

# pop() - 删除并返回值
age = person.pop("age")
print(f"pop('age') 返回: {age}, 字典: {person}")

# popitem() - 删除并返回最后一个键值对（Python 3.7+保证顺序）
item = person.popitem()
print(f"popitem() 返回: {item}, 字典: {person}")

# clear() - 清空字典
person_copy = {"name": "李四", "age": 30}
person_copy.clear()
print(f"clear 后: {person_copy}")

# ==================== 字典查询 ====================
print("\n===== 字典查询 =====")

person = {"name": "张三", "age": 25, "city": "北京"}

# in - 检查键是否存在
print(f"'name' in person: {'name' in person}")
print(f"'job' in person: {'job' in person}")

# keys() - 获取所有键
print(f"所有键: {person.keys()}")

# values() - 获取所有值
print(f"所有值: {person.values()}")

# items() - 获取所有键值对
print(f"所有键值对: {person.items()}")

# len() - 获取键值对数量
print(f"字典长度: {len(person)}")

# ==================== 遍历字典 ====================
print("\n===== 遍历字典 =====")

person = {"name": "张三", "age": 25, "city": "北京"}

# 遍历键
print("遍历键:")
for key in person:
    print(f"{key}: {person[key]}")

# 遍历键值对
print("\n遍历键值对:")
for key, value in person.items():
    print(f"{key}: {value}")

# 遍历值
print("\n遍历值:")
for value in person.values():
    print(value)

# ==================== 字典方法 ====================
print("\n===== 字典方法 =====")

# setdefault() - 如果键不存在，设置默认值
person = {"name": "张三", "age": 25}
job = person.setdefault("job", "工程师")
print(f"setdefault 返回: {job}, 字典: {person}")

age = person.setdefault("age", 30)
print(f"已存在的键: {age}, 字典: {person}")

# fromkeys() - 创建字典，所有键的值相同
keys = ["a", "b", "c"]
new_dict = dict.fromkeys(keys, 0)
print(f"fromkeys: {new_dict}")

# copy() - 浅复制
original = {"a": 1, "b": 2}
copied = original.copy()
copied["a"] = 100
print(f"原字典: {original}")
print(f"复制字典: {copied}")

# ==================== 嵌套字典 ====================
print("\n===== 嵌套字典 =====")

students = {
    "001": {"name": "张三", "age": 20, "score": 85},
    "002": {"name": "李四", "age": 22, "score": 92},
    "003": {"name": "王五", "age": 21, "score": 78}
}

print("学生信息:")
for student_id, info in students.items():
    print(f"学号 {student_id}: {info['name']}, {info['age']}岁, 分数{info['score']}")

# 访问嵌套值
print(f"\n学号 002 的姓名: {students['002']['name']}")

# ==================== 字典推导式 ====================
print("\n===== 字典推导式 =====")

# 基本语法
squares = {x: x**2 for x in range(1, 6)}
print(f"平方数: {squares}")

# 带条件
even_squares = {x: x**2 for x in range(1, 11) if x % 2 == 0}
print(f"偶数的平方: {even_squares}")

# 交换键值
original = {"a": 1, "b": 2, "c": 3}
swapped = {v: k for k, v in original.items()}
print(f"交换键值: {swapped}")

# 过滤字典
person = {"name": "张三", "age": 25, "city": "北京", "job": "工程师"}
filtered = {k: v for k, v in person.items() if k != "age"}
print(f"过滤后: {filtered}")

# ==================== 合并字典 ====================
print("\n===== 合并字典 =====")

dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
dict3 = {"b": 20, "e": 5}

# 方法1：update()
merged1 = dict1.copy()
merged1.update(dict2)
print(f"使用 update: {merged1}")

# 方法2：** 解包（Python 3.5+）
merged2 = {**dict1, **dict2, **dict3}
print(f"使用解包: {merged2}")

# 方法3：| 运算符（Python 3.9+）
merged3 = dict1 | dict2 | dict3
print(f"使用 | 运算符: {merged3}")

# ==================== 默认字典 ====================
print("\n===== 默认字典 =====")

from collections import defaultdict

# 普通字典
word_count = {}
text = "hello world hello python"
for word in text.split():
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1
print(f"普通字典计数: {word_count}")

# 使用 defaultdict
word_count2 = defaultdict(int)
for word in text.split():
    word_count2[word] += 1
print(f"defaultdict 计数: {dict(word_count2)}")

# ==================== 有序字典 ====================
print("\n===== 有序字典 =====")

from collections import OrderedDict

# Python 3.7+ 普通字典已经保持插入顺序
regular_dict = {}
regular_dict["c"] = 3
regular_dict["a"] = 1
regular_dict["b"] = 2
print(f"普通字典: {regular_dict}")

# OrderedDict 提供额外的顺序相关方法
ordered = OrderedDict()
ordered["c"] = 3
ordered["a"] = 1
ordered["b"] = 2
print(f"有序字典: {ordered}")

# move_to_end()
ordered.move_to_end("a")
print(f"移动 'a' 到末尾: {ordered}")

# ==================== 实战示例：统计字符出现次数 ====================
print("\n===== 实战示例：统计字符出现次数 =====")

text = "hello world"
char_count = {}
for char in text:
    char_count[char] = char_count.get(char, 0) + 1

for char, count in char_count.items():
    print(f"'{char}': {count}")

# 使用 Counter
from collections import Counter
char_count2 = Counter(text)
print(f"\n使用 Counter: {char_count2}")
print(f"最常见的 3 个: {char_count2.most_common(3)}")

# ==================== 实战示例：分组 ====================
print("\n===== 实战示例：分组 =====")

students = [
    {"name": "张三", "grade": "A"},
    {"name": "李四", "grade": "B"},
    {"name": "王五", "grade": "A"},
    {"name": "赵六", "grade": "C"},
    {"name": "钱七", "grade": "B"}
]

# 按成绩分组
groups = {}
for student in students:
    grade = student["grade"]
    if grade not in groups:
        groups[grade] = []
    groups[grade].append(student["name"])

print("按成绩分组:")
for grade, names in groups.items():
    print(f"{grade}: {names}")

# ==================== 实战示例：配置管理 ====================
print("\n===== 实战示例：配置管理 =====")

# 默认配置
default_config = {
    "host": "localhost",
    "port": 8080,
    "debug": False,
    "timeout": 30
}

# 用户配置
user_config = {
    "port": 3000,
    "debug": True
}

# 合并配置
final_config = {**default_config, **user_config}
print(f"最终配置: {final_config}")

# ==================== 实战示例：缓存 ====================
print("\n===== 实战示例：缓存 =====")

cache = {}


def expensive_function(n):
    """模拟耗时计算"""
    if n in cache:
        print(f"从缓存获取 {n}")
        return cache[n]
    else:
        print(f"计算 {n}")
        result = n ** 2  # 模拟复杂计算
        cache[n] = result
        return result


print(expensive_function(5))
print(expensive_function(5))  # 第二次从缓存获取
print(expensive_function(10))
