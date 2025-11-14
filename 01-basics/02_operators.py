"""
Python 基础：运算符
"""

# ==================== 算术运算符 ====================
print("===== 算术运算符 =====")

a, b = 10, 3

print(f"加法: {a} + {b} = {a + b}")
print(f"减法: {a} - {b} = {a - b}")
print(f"乘法: {a} * {b} = {a * b}")
print(f"除法: {a} / {b} = {a / b}")  # 结果是浮点数
print(f"整除: {a} // {b} = {a // b}")  # 向下取整
print(f"取模: {a} % {b} = {a % b}")  # 余数
print(f"幂运算: {a} ** {b} = {a ** b}")  # 10 的 3 次方

# ==================== 比较运算符 ====================
print("\n===== 比较运算符 =====")

x, y = 5, 8

print(f"{x} == {y}: {x == y}")  # 等于
print(f"{x} != {y}: {x != y}")  # 不等于
print(f"{x} > {y}: {x > y}")   # 大于
print(f"{x} < {y}: {x < y}")   # 小于
print(f"{x} >= {y}: {x >= y}")  # 大于等于
print(f"{x} <= {y}: {x <= y}")  # 小于等于

# ==================== 逻辑运算符 ====================
print("\n===== 逻辑运算符 =====")

p, q = True, False

print(f"p and q: {p and q}")  # 与运算
print(f"p or q: {p or q}")    # 或运算
print(f"not p: {not p}")      # 非运算

# 实际应用
age = 20
has_id = True
can_enter = age >= 18 and has_id
print(f"年龄 {age}，有证件 {has_id}，能否进入: {can_enter}")

# ==================== 赋值运算符 ====================
print("\n===== 赋值运算符 =====")

num = 10
print(f"初始值: {num}")

num += 5  # 等同于 num = num + 5
print(f"num += 5: {num}")

num -= 3  # 等同于 num = num - 3
print(f"num -= 3: {num}")

num *= 2  # 等同于 num = num * 2
print(f"num *= 2: {num}")

num /= 4  # 等同于 num = num / 4
print(f"num /= 4: {num}")

num //= 2  # 等同于 num = num // 2
print(f"num //= 2: {num}")

num %= 3  # 等同于 num = num % 3
print(f"num %= 3: {num}")

num **= 3  # 等同于 num = num ** 3
print(f"num **= 3: {num}")

# ==================== 成员运算符 ====================
print("\n===== 成员运算符 =====")

fruits = ["苹果", "香蕉", "橙子"]

print(f"'苹果' in fruits: {'苹果' in fruits}")
print(f"'葡萄' in fruits: {'葡萄' in fruits}")
print(f"'葡萄' not in fruits: {'葡萄' not in fruits}")

# ==================== 身份运算符 ====================
print("\n===== 身份运算符 =====")

# is 和 == 的区别
list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = list1

print(f"list1 == list2: {list1 == list2}")  # True，内容相同
print(f"list1 is list2: {list1 is list2}")  # False，不是同一个对象
print(f"list1 is list3: {list1 is list3}")  # True，是同一个对象

# 小整数对象池（-5 到 256）
a = 100
b = 100
print(f"a is b (100): {a is b}")  # True，小整数被缓存

c = 1000
d = 1000
print(f"c is d (1000): {c is d}")  # False，大整数不缓存

# ==================== 运算符优先级 ====================
print("\n===== 运算符优先级 =====")

# 从高到低：
# 1. **（幂运算）
# 2. *、/、//、%
# 3. +、-
# 4. ==、!=、>、<、>=、<=
# 5. not
# 6. and
# 7. or

result = 2 + 3 * 4
print(f"2 + 3 * 4 = {result}")  # 14，先乘后加

result = (2 + 3) * 4
print(f"(2 + 3) * 4 = {result}")  # 20，括号优先

result = 2 ** 3 ** 2
print(f"2 ** 3 ** 2 = {result}")  # 512，幂运算从右向左

result = 10 > 5 and 3 < 7 or False
print(f"10 > 5 and 3 < 7 or False = {result}")  # True
