"""
Python 数据结构：列表 (List)
"""

# ==================== 列表创建 ====================
print("===== 列表创建 =====")

# 空列表
empty_list = []
also_empty = list()

# 包含元素的列表
numbers = [1, 2, 3, 4, 5]
fruits = ["苹果", "香蕉", "橙子"]
mixed = [1, "hello", 3.14, True]  # 可以包含不同类型

print(f"数字列表: {numbers}")
print(f"水果列表: {fruits}")
print(f"混合列表: {mixed}")

# ==================== 列表访问 ====================
print("\n===== 列表访问 =====")

fruits = ["苹果", "香蕉", "橙子", "葡萄", "西瓜"]

# 通过索引访问（从 0 开始）
print(f"第一个元素: {fruits[0]}")
print(f"第三个元素: {fruits[2]}")

# 负索引（从后往前）
print(f"最后一个元素: {fruits[-1]}")
print(f"倒数第二个元素: {fruits[-2]}")

# ==================== 列表切片 ====================
print("\n===== 列表切片 =====")

numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# [start:end] - 不包含 end
print(f"numbers[2:5]: {numbers[2:5]}")

# [:end] - 从开始到 end
print(f"numbers[:4]: {numbers[:4]}")

# [start:] - 从 start 到结束
print(f"numbers[6:]: {numbers[6:]}")

# [start:end:step] - 指定步长
print(f"numbers[::2]: {numbers[::2]}")  # 每隔一个
print(f"numbers[1::2]: {numbers[1::2]}")  # 从索引 1 开始，每隔一个

# 反转列表
print(f"numbers[::-1]: {numbers[::-1]}")

# ==================== 列表修改 ====================
print("\n===== 列表修改 =====")

fruits = ["苹果", "香蕉", "橙子"]
print(f"原列表: {fruits}")

# 修改单个元素
fruits[1] = "草莓"
print(f"修改后: {fruits}")

# 修改多个元素
numbers = [0, 1, 2, 3, 4]
numbers[1:3] = [10, 20]
print(f"批量修改: {numbers}")

# ==================== 列表添加元素 ====================
print("\n===== 列表添加元素 =====")

fruits = ["苹果", "香蕉"]

# append() - 在末尾添加单个元素
fruits.append("橙子")
print(f"append 后: {fruits}")

# insert() - 在指定位置插入元素
fruits.insert(1, "草莓")
print(f"insert 后: {fruits}")

# extend() - 添加多个元素
fruits.extend(["葡萄", "西瓜"])
print(f"extend 后: {fruits}")

# + 运算符
more_fruits = fruits + ["芒果", "樱桃"]
print(f"+ 运算符: {more_fruits}")

# ==================== 列表删除元素 ====================
print("\n===== 列表删除元素 =====")

fruits = ["苹果", "香蕉", "橙子", "葡萄", "西瓜"]

# remove() - 删除指定值的第一个匹配项
fruits.remove("橙子")
print(f"remove 后: {fruits}")

# pop() - 删除指定索引的元素（默认最后一个）
last = fruits.pop()
print(f"pop() 返回: {last}, 列表: {fruits}")

second = fruits.pop(1)
print(f"pop(1) 返回: {second}, 列表: {fruits}")

# del - 删除指定索引或切片
numbers = [0, 1, 2, 3, 4, 5]
del numbers[2]
print(f"del numbers[2]: {numbers}")

del numbers[1:3]
print(f"del numbers[1:3]: {numbers}")

# clear() - 清空列表
fruits_copy = ["苹果", "香蕉"]
fruits_copy.clear()
print(f"clear 后: {fruits_copy}")

# ==================== 列表查询 ====================
print("\n===== 列表查询 =====")

numbers = [1, 2, 3, 2, 4, 2, 5]

# index() - 查找元素首次出现的索引
print(f"2 的索引: {numbers.index(2)}")
print(f"从索引 2 开始查找 2: {numbers.index(2, 2)}")

# count() - 统计元素出现次数
print(f"2 出现的次数: {numbers.count(2)}")

# in - 判断元素是否存在
print(f"3 in numbers: {3 in numbers}")
print(f"10 in numbers: {10 in numbers}")

# ==================== 列表排序 ====================
print("\n===== 列表排序 =====")

numbers = [3, 1, 4, 1, 5, 9, 2, 6]

# sort() - 原地排序
numbers_copy = numbers.copy()
numbers_copy.sort()
print(f"sort() 升序: {numbers_copy}")

numbers_copy = numbers.copy()
numbers_copy.sort(reverse=True)
print(f"sort() 降序: {numbers_copy}")

# sorted() - 返回新列表
sorted_numbers = sorted(numbers)
print(f"原列表: {numbers}")
print(f"sorted() 结果: {sorted_numbers}")

# reverse() - 反转列表
numbers_copy = numbers.copy()
numbers_copy.reverse()
print(f"reverse() 后: {numbers_copy}")

# ==================== 列表其他操作 ====================
print("\n===== 列表其他操作 =====")

numbers = [1, 2, 3, 4, 5]

# len() - 获取长度
print(f"列表长度: {len(numbers)}")

# min() / max() / sum()
print(f"最小值: {min(numbers)}")
print(f"最大值: {max(numbers)}")
print(f"总和: {sum(numbers)}")

# copy() - 复制列表
original = [1, 2, 3]
shallow_copy = original.copy()
shallow_copy[0] = 100
print(f"原列表: {original}")
print(f"复制列表: {shallow_copy}")

# ==================== 列表推导式 ====================
print("\n===== 列表推导式 =====")

# 基本语法
squares = [x**2 for x in range(1, 6)]
print(f"平方数: {squares}")

# 带条件
even_squares = [x**2 for x in range(1, 11) if x % 2 == 0]
print(f"偶数的平方: {even_squares}")

# 嵌套
matrix = [[i*j for j in range(1, 4)] for i in range(1, 4)]
print(f"矩阵:")
for row in matrix:
    print(row)

# ==================== 二维列表 ====================
print("\n===== 二维列表 =====")

# 创建二维列表
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print("矩阵:")
for row in matrix:
    print(row)

# 访问元素
print(f"matrix[0][0]: {matrix[0][0]}")
print(f"matrix[1][2]: {matrix[1][2]}")

# 修改元素
matrix[1][1] = 50
print(f"修改后的矩阵: {matrix}")

# ==================== 实战示例：过滤列表 ====================
print("\n===== 实战示例：过滤列表 =====")

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# 筛选偶数
even_numbers = [n for n in numbers if n % 2 == 0]
print(f"偶数: {even_numbers}")

# 使用 filter()
even_numbers_2 = list(filter(lambda x: x % 2 == 0, numbers))
print(f"使用 filter: {even_numbers_2}")

# ==================== 实战示例：列表去重 ====================
print("\n===== 实战示例：列表去重 =====")

numbers = [1, 2, 2, 3, 3, 3, 4, 4, 5]

# 方法1：使用 set
unique_1 = list(set(numbers))
print(f"使用 set: {unique_1}")

# 方法2：保持顺序
unique_2 = []
for num in numbers:
    if num not in unique_2:
        unique_2.append(num)
print(f"保持顺序: {unique_2}")

# ==================== 实战示例：列表合并 ====================
print("\n===== 实战示例：列表合并 =====")

list1 = [1, 2, 3]
list2 = [4, 5, 6]

# 方法1：+ 运算符
merged_1 = list1 + list2
print(f"使用 +: {merged_1}")

# 方法2：extend()
merged_2 = list1.copy()
merged_2.extend(list2)
print(f"使用 extend: {merged_2}")

# 方法3：解包
merged_3 = [*list1, *list2]
print(f"使用解包: {merged_3}")

# ==================== 实战示例：找出两个列表的交集和差集 ====================
print("\n===== 实战示例：交集和差集 =====")

list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]

# 交集
intersection = [x for x in list1 if x in list2]
print(f"交集: {intersection}")

# 差集
difference = [x for x in list1 if x not in list2]
print(f"差集: {difference}")

# 并集
union = list(set(list1 + list2))
print(f"并集: {union}")
