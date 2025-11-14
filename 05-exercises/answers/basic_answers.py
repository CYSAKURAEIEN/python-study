"""
基础练习题答案
"""

# ==================== 1. 变量和数据类型 ====================
print("===== 1. 变量和数据类型 =====")

# 1.1 创建变量
name = "张三"
age = 25
height = 1.75
print(f"姓名: {name}, 年龄: {age}, 身高: {height}m")

# 1.2 类型转换
str_num = "123"
result = int(str_num) + 100
print(f"结果: {result}")

# 1.3 创建列表
fruits = ["苹果", "香蕉", "橙子"]
print(f"水果: {fruits}")

# ==================== 2. 运算符 ====================
print("\n===== 2. 运算符 =====")

# 2.1 基本运算
a, b = 23, 17
print(f"和: {a + b}")
print(f"差: {a - b}")
print(f"积: {a * b}")
print(f"商: {a / b}")
print(f"余数: {a % b}")

# 2.2 逻辑判断
num = 25
result = num > 20 and num < 30
print(f"{num} 在 20 到 30 之间: {result}")

# 2.3 三元运算符
x = 10
result = "正数" if x > 0 else "非正数"
print(f"{x} 是 {result}")

# ==================== 3. 条件语句 ====================
print("\n===== 3. 条件语句 =====")


# 3.1 判断正负零
def check_number(n):
    if n > 0:
        return "正数"
    elif n < 0:
        return "负数"
    else:
        return "零"


print(f"10 是 {check_number(10)}")
print(f"-5 是 {check_number(-5)}")
print(f"0 是 {check_number(0)}")


# 3.2 分数等级
def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


print(f"95分等级: {get_grade(95)}")
print(f"75分等级: {get_grade(75)}")


# 3.3 判断闰年
def is_leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


print(f"2024 是闰年: {is_leap_year(2024)}")
print(f"2023 是闰年: {is_leap_year(2023)}")

# ==================== 4. 循环语句 ====================
print("\n===== 4. 循环语句 =====")

# 4.1 打印 1 到 10
print("1 到 10:")
for i in range(1, 11):
    print(i, end=" ")
print()

# 4.2 计算 1 到 100 的和
total = 0
i = 1
while i <= 100:
    total += i
    i += 1
print(f"\n1 到 100 的和: {total}")

# 4.3 九九乘法表
print("\n九九乘法表:")
for i in range(1, 10):
    for j in range(1, i + 1):
        print(f"{j}x{i}={i*j}", end="\t")
    print()


# 4.4 找出素数
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


primes = [n for n in range(1, 101) if is_prime(n)]
print(f"\n1 到 100 的素数: {primes}")

# ==================== 5. 函数 ====================
print("\n===== 5. 函数 =====")


# 5.1 判断偶数
def is_even(n):
    return n % 2 == 0


print(f"10 是偶数: {is_even(10)}")
print(f"7 是偶数: {is_even(7)}")


# 5.2 最大公约数
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


print(f"48 和 18 的最大公约数: {gcd(48, 18)}")


# 5.3 温度转换
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32


print(f"25°C = {celsius_to_fahrenheit(25)}°F")


# 5.4 斐波那契数列
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


print(f"第 10 个斐波那契数: {fibonacci(10)}")

# ==================== 6. 列表 ====================
print("\n===== 6. 列表 =====")

# 6.1 反转列表
numbers = [1, 2, 3, 4, 5]
reversed_numbers = numbers[::-1]
print(f"反转: {reversed_numbers}")

# 6.2 最大值和最小值
numbers = [3, 7, 2, 9, 4, 1, 8]
print(f"最大值: {max(numbers)}")
print(f"最小值: {min(numbers)}")

# 6.3 合并列表
list1 = [1, 2, 3]
list2 = [4, 5, 6]
merged = list1 + list2
print(f"合并: {merged}")

# 6.4 去重
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 5]
unique = list(set(numbers))
print(f"去重: {unique}")

# ==================== 7. 字典 ====================
print("\n===== 7. 字典 =====")

# 7.1 学生信息
student = {
    "name": "张三",
    "age": 20,
    "score": 85
}
print(f"学生: {student}")

# 7.2 字符统计
text = "hello world"
char_count = {}
for char in text:
    char_count[char] = char_count.get(char, 0) + 1
print(f"字符统计: {char_count}")

# 7.3 合并字典
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged = {**dict1, **dict2}
print(f"合并字典: {merged}")

# 7.4 按值排序
scores = {"Alice": 85, "Bob": 92, "Charlie": 78}
sorted_scores = dict(sorted(scores.items(), key=lambda x: x[1], reverse=True))
print(f"按分数排序: {sorted_scores}")

# ==================== 8. 集合 ====================
print("\n===== 8. 集合 =====")

# 8.1 集合运算
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}
print(f"并集: {set1 | set2}")
print(f"交集: {set1 & set2}")
print(f"差集: {set1 - set2}")

# 8.2 子集判断
subset = {1, 2}
superset = {1, 2, 3, 4}
print(f"{subset} 是 {superset} 的子集: {subset.issubset(superset)}")

# 8.3 使用集合去重
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 5]
unique = list(set(numbers))
print(f"去重: {unique}")

# ==================== 9. 字符串 ====================
print("\n===== 9. 字符串 =====")

# 9.1 标题格式
text = "hello world"
print(f"标题格式: {text.title()}")

# 9.2 统计字符
text = "hello world"
count = text.count('l')
print(f"'l' 出现次数: {count}")


# 9.3 回文判断
def is_palindrome(s):
    s = s.lower().replace(" ", "")
    return s == s[::-1]


print(f"'racecar' 是回文: {is_palindrome('racecar')}")
print(f"'hello' 是回文: {is_palindrome('hello')}")

# 9.4 分割字符串
text = "apple,banana,orange"
fruits = text.split(',')
print(f"分割结果: {fruits}")
