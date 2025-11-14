"""
Python 基础：循环语句
"""

# ==================== for 循环 ====================
print("===== for 循环 =====")

# 遍历列表
fruits = ["苹果", "香蕉", "橙子"]
for fruit in fruits:
    print(f"我喜欢吃{fruit}")

# ==================== range() 函数 ====================
print("\n===== range() 函数 =====")

# range(stop) - 从 0 到 stop-1
print("range(5):")
for i in range(5):
    print(i, end=" ")
print()

# range(start, stop) - 从 start 到 stop-1
print("\nrange(1, 6):")
for i in range(1, 6):
    print(i, end=" ")
print()

# range(start, stop, step) - 指定步长
print("\nrange(0, 10, 2):")
for i in range(0, 10, 2):
    print(i, end=" ")
print()

# 倒序
print("\nrange(10, 0, -1):")
for i in range(10, 0, -1):
    print(i, end=" ")
print()

# ==================== while 循环 ====================
print("\n\n===== while 循环 =====")

count = 1
while count <= 5:
    print(f"计数: {count}")
    count += 1

# ==================== break 语句 ====================
print("\n===== break 语句 =====")

# break 用于跳出循环
for i in range(1, 11):
    if i == 6:
        print("遇到 6，跳出循环")
        break
    print(i)

# ==================== continue 语句 ====================
print("\n===== continue 语句 =====")

# continue 用于跳过当前迭代
for i in range(1, 11):
    if i % 2 == 0:
        continue  # 跳过偶数
    print(i)

# ==================== else 子句 ====================
print("\n===== 循环的 else 子句 =====")

# for-else：循环正常结束时执行 else
for i in range(5):
    print(i)
else:
    print("循环正常结束")

# while-else
count = 0
while count < 3:
    print(count)
    count += 1
else:
    print("while 循环正常结束")

# break 会跳过 else
print("\nbreak 会跳过 else:")
for i in range(5):
    if i == 3:
        break
    print(i)
else:
    print("这句不会执行")

# ==================== 嵌套循环 ====================
print("\n===== 嵌套循环 =====")

# 打印九九乘法表
print("九九乘法表:")
for i in range(1, 10):
    for j in range(1, i + 1):
        print(f"{j}x{i}={i*j}", end="\t")
    print()

# ==================== 遍历字符串 ====================
print("\n===== 遍历字符串 =====")

message = "Python"
for char in message:
    print(char, end=" ")
print()

# ==================== 遍历字典 ====================
print("\n===== 遍历字典 =====")

student = {"name": "张三", "age": 20, "grade": "A"}

# 遍历键
print("遍历键:")
for key in student:
    print(key)

# 遍历值
print("\n遍历值:")
for value in student.values():
    print(value)

# 遍历键值对
print("\n遍历键值对:")
for key, value in student.items():
    print(f"{key}: {value}")

# ==================== enumerate() 函数 ====================
print("\n===== enumerate() 函数 =====")

# 同时获取索引和值
colors = ["红", "绿", "蓝"]
for index, color in enumerate(colors):
    print(f"索引 {index}: {color}")

# 指定起始索引
print("\n指定起始索引:")
for index, color in enumerate(colors, start=1):
    print(f"第 {index} 个颜色: {color}")

# ==================== zip() 函数 ====================
print("\n===== zip() 函数 =====")

# 同时遍历多个列表
names = ["张三", "李四", "王五"]
ages = [20, 22, 21]
scores = [85, 90, 88]

for name, age, score in zip(names, ages, scores):
    print(f"{name}, 年龄: {age}, 分数: {score}")

# ==================== 列表推导式 ====================
print("\n===== 列表推导式 =====")

# 基本语法：[expression for item in iterable]
squares = [x ** 2 for x in range(1, 6)]
print(f"平方数: {squares}")

# 带条件的列表推导式
even_numbers = [x for x in range(1, 11) if x % 2 == 0]
print(f"偶数: {even_numbers}")

# 嵌套列表推导式
matrix = [[i * j for j in range(1, 4)] for i in range(1, 4)]
print(f"矩阵: {matrix}")

# ==================== 实战示例：求和 ====================
print("\n===== 实战示例：求和 =====")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
total = 0
for num in numbers:
    total += num
print(f"1 到 10 的和: {total}")

# 使用内置函数
print(f"使用 sum(): {sum(numbers)}")

# ==================== 实战示例：查找最大值 ====================
print("\n===== 实战示例：查找最大值 =====")

numbers = [45, 23, 89, 12, 67, 34]
max_num = numbers[0]
for num in numbers:
    if num > max_num:
        max_num = num
print(f"最大值: {max_num}")

# 使用内置函数
print(f"使用 max(): {max(numbers)}")

# ==================== 实战示例：统计字符 ====================
print("\n===== 实战示例：统计字符 =====")

text = "hello world"
char_count = {}
for char in text:
    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1

for char, count in char_count.items():
    print(f"'{char}': {count}")

# ==================== 实战示例：斐波那契数列 ====================
print("\n===== 实战示例：斐波那契数列 =====")

n = 10
a, b = 0, 1
print("前 10 个斐波那契数:")
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b
print()
